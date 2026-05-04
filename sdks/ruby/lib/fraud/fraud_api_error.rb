module Fraud
  class FraudApiError < StandardError
    attr_reader :status_code, :code, :details, :request_id

    def initialize(status_code:, code:, message:, details: {}, request_id: nil)
      super(message)
      @status_code = status_code
      @code = code
      @details = details || {}
      @request_id = request_id
    end
  end
end
