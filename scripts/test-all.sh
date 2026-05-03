#!/usr/bin/env bash
set -euo pipefail

(cd backend && pytest)
(cd sdks/javascript && npm test)
(cd sdks/java && ./gradlew test)
(cd sdks/php && composer test)
(cd sdks/ruby && bundle exec rspec)
