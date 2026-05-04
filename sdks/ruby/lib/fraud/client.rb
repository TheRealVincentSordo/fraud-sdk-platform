require "json"
require "net/http"
require "securerandom"
require "uri"

require_relative "fraud_api_error"

module Fraud
  class Client
    RETRYABLE_STATUS = [408, 429, 500, 502, 503, 504].freeze

    def initialize(api_key:, base_url:, timeout_seconds: 5, max_retries: 3, http_handler: nil, sleep_handler: nil)
      @api_key = api_key
      @base_url = base_url.sub(%r{/$}, "")
      @timeout_seconds = timeout_seconds
      @max_retries = max_retries
      @http_handler = http_handler
      @sleep_handler = sleep_handler || ->(seconds) { sleep(seconds) }
    end

    def create_customer(payload = {}, **options)
      request("POST", "/api/v1/customers", payload, idempotency_key: options[:idempotency_key])
    end

    def create_transaction(payload = {}, **options)
      request("POST", "/api/v1/transactions", payload, idempotency_key: options[:idempotency_key])
    end

    def evaluate_fraud(payload = {}, **options)
      request("POST", "/api/v1/fraud-decisions/evaluate", payload, idempotency_key: options[:idempotency_key])
    end

    def list_risk_rules
      request("GET", "/api/v1/risk-rules")
    end

    def request(method, path, payload = nil, idempotency_key: nil)
      headers = {
        "Authorization" => "Bearer #{@api_key}",
        "Accept" => "application/json"
      }
      headers["Content-Type"] = "application/json" unless payload.nil?
      headers["Idempotency-Key"] = idempotency_key || SecureRandom.uuid if method == "POST"

      last_error = nil
      (0..@max_retries).each do |attempt|
        begin
          response = send_request(method, path, headers, payload)
          return response[:body] if response[:status] >= 200 && response[:status] < 300

          raise normalize_error(response) unless RETRYABLE_STATUS.include?(response[:status]) && attempt < @max_retries
        rescue FraudApiError
          raise
        rescue StandardError => e
          last_error = e
          raise if attempt == @max_retries
        end
        @sleep_handler.call([1.0, (0.1 * (2**attempt)) + rand(0.025)].min)
      end
      raise last_error
    end

    private

    def send_request(method, path, headers, payload)
      return @http_handler.call(method, "#{@base_url}#{path}", headers, payload) if @http_handler

      uri = URI("#{@base_url}#{path}")
      request = Net::HTTP.const_get(method.capitalize).new(uri)
      headers.each { |name, value| request[name] = value }
      request.body = JSON.generate(payload) unless payload.nil?

      http = Net::HTTP.new(uri.host, uri.port)
      http.use_ssl = uri.scheme == "https"
      http.open_timeout = @timeout_seconds
      http.read_timeout = @timeout_seconds
      response = http.request(request)
      {
        status: response.code.to_i,
        body: response.body.to_s.empty? ? {} : JSON.parse(response.body),
        headers: response.each_header.to_h
      }
    end

    def normalize_error(response)
      body = response[:body] || {}
      error = body["error"] || body[:error] || {}
      FraudApiError.new(
        status_code: response[:status],
        code: error["code"] || error[:code] || "api_error",
        message: error["message"] || error[:message] || "Request failed",
        details: error["details"] || error[:details] || {},
        request_id: body["request_id"] || body[:request_id]
      )
    end
  end
end
