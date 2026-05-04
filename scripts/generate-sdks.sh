#!/usr/bin/env bash
set -euo pipefail

SPEC="openapi/openapi.yaml"
GENERATOR="${OPENAPI_GENERATOR:-openapi-generator-cli}"
if ! command -v "$GENERATOR" >/dev/null 2>&1; then
  GENERATOR="npx @openapitools/openapi-generator-cli"
fi

$GENERATOR generate -i "$SPEC" -g typescript-fetch -o sdks/javascript/generated --additional-properties=npmName=@fraud/sdk-generated
$GENERATOR generate -i "$SPEC" -g java -o sdks/java/generated --additional-properties=library=okhttp-gson,artifactId=fraud-sdk-generated,groupId=com.example.fraud
$GENERATOR generate -i "$SPEC" -g php -o sdks/php/generated --additional-properties=invokerPackage=Fraud\\Generated
$GENERATOR generate -i "$SPEC" -g ruby -o sdks/ruby/generated --additional-properties=gemName=fraud-sdk-generated,moduleName=FraudGenerated
$GENERATOR generate -i "$SPEC" -g python -o sdks/python/generated --additional-properties=packageName=fraud_sdk_generated,projectName=fraud-sdk-generated
