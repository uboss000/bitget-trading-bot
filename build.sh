#!/usr/bin/env bash
set -e
echo "🚀 Installing stable dependencies..."
pip install --upgrade pip==25.1.1 setuptools==68.2.2 wheel==0.41.2
pip install -r requirements.txt
