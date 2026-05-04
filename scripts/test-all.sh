#!/usr/bin/env bash
set -euo pipefail

if [ -d "$HOME/.rbenv/shims" ]; then
  export PATH="$HOME/.rbenv/shims:$PATH"
fi

(cd backend && .venv/bin/python -m pytest)
(cd sdks/javascript && npm test)
(cd sdks/java && ./gradlew test)
(cd sdks/php && composer test)
(cd sdks/python && ../../backend/.venv/bin/python -m pytest)
(cd sdks/ruby && bundle exec rspec)
