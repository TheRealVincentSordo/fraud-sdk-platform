#!/usr/bin/env bash
set -euo pipefail

SPEC="openapi/openapi.yaml"

openapi-generator-cli generate -i "$SPEC" -g typescript-fetch -o sdks/javascript/generated --additional-properties=npmName=@fraud/sdk-generated
openapi-generator-cli generate -i "$SPEC" -g java -o sdks/java/generated --additional-properties=library=okhttp-gson,artifactId=fraud-sdk-generated,groupId=com.example.fraud
openapi-generator-cli generate -i "$SPEC" -g php -o sdks/php/generated --additional-properties=invokerPackage=Fraud\Generated
openapi-generator-cli generate -i "$SPEC" -g ruby -o sdks/ruby/generated --additional-properties=gemName=fraud-sdk-generated,moduleName=FraudGenerated
