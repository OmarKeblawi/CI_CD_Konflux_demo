#!/bin/bash
set -e

# 1. CI STEP: Integration & Testing
echo "--- CI START: Testing Code ---"
python3 -m pytest tests/
if [ $? -ne 0 ]; then
    echo "❌ CI FAILED: Tests did not pass. Build aborted."
    exit 1
fi
echo "✅ CI PASSED"

# 2. CD STEP: Secure Building (Konflux-style)
echo "--- CD START: Secure Build ---"
podman build -t my-app-prod:latest .
# Konflux would generate an SBOM here
echo "📦 Artifact created: my-app-prod"
echo "✅ CD PASSED: Code is ready for release."