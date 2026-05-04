require "fraud"

RSpec.describe Fraud::Client do
  def client(handler, retries: 0)
    described_class.new(
      api_key: "secret",
      base_url: "http://example.test",
      max_retries: retries,
      http_handler: handler,
      sleep_handler: ->(_) {}
    )
  end

  it "adds authorization header" do
    seen = nil
    sdk = client(->(_method, _url, headers, _payload) {
      seen = headers
      { status: 201, body: { "id" => "cust_1" }, headers: {} }
    })

    sdk.create_customer("external_id" => "cust_1")

    expect(seen["Authorization"]).to eq("Bearer secret")
  end

  it "retries 503 then succeeds" do
    calls = 0
    sdk = client(->(_method, _url, _headers, _payload) {
      calls += 1
      calls == 1 ? { status: 503, body: {}, headers: {} } : { status: 201, body: { "id" => "cust_1" }, headers: {} }
    }, retries: 2)

    sdk.create_customer("external_id" => "cust_1")

    expect(calls).to eq(2)
  end

  it "does not retry 400" do
    calls = 0
    sdk = client(->(_method, _url, _headers, _payload) {
      calls += 1
      { status: 400, body: { "error" => { "code" => "validation_error", "message" => "bad", "details" => {} } }, headers: {} }
    }, retries: 2)

    expect { sdk.create_customer({}) }.to raise_error(Fraud::FraudApiError)
    expect(calls).to eq(1)
  end

  it "adds idempotency key for POST" do
    seen = nil
    sdk = client(->(_method, _url, headers, _payload) {
      seen = headers
      { status: 201, body: { "id" => "cust_1" }, headers: {} }
    })

    sdk.create_customer("external_id" => "cust_1")

    expect(seen["Idempotency-Key"]).not_to be_empty
  end

  it "normalizes API error" do
    sdk = client(->(_method, _url, _headers, _payload) {
      {
        status: 422,
        body: { "error" => { "code" => "validation_error", "message" => "Invalid", "details" => { "field" => "external_id" } }, "request_id" => "req_1" },
        headers: {}
      }
    })

    expect { sdk.create_customer({}) }.to raise_error(Fraud::FraudApiError) { |error|
      expect(error.status_code).to eq(422)
      expect(error.code).to eq("validation_error")
      expect(error.request_id).to eq("req_1")
    }
  end
end
