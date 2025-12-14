#!/bin/bash
# Test using Docker (exact Hugging Face environment simulation)

echo "🐳 Testing with Docker (Hugging Face environment simulation)..."
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Docker
echo "1. Checking Docker..."
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker not found${NC}"
    echo "Install Docker: https://docs.docker.com/get-docker/"
    exit 1
fi
echo -e "${GREEN}✅ Docker found${NC}"

# Check if Docker is running
if ! docker info &> /dev/null; then
    echo -e "${RED}❌ Docker is not running${NC}"
    echo "Start Docker and try again"
    exit 1
fi
echo -e "${GREEN}✅ Docker is running${NC}"

# Build image
echo ""
echo "2. Building Docker image..."
if docker build -t cybersecurity-app . 2>&1 | tee /tmp/docker_build.log; then
    echo -e "${GREEN}✅ Image built successfully${NC}"
else
    echo -e "${RED}❌ Build failed${NC}"
    echo "Check /tmp/docker_build.log for details"
    exit 1
fi

# Stop any existing container
echo ""
echo "3. Stopping existing containers (if any)..."
docker stop cybersecurity-app-test 2>/dev/null || true
docker rm cybersecurity-app-test 2>/dev/null || true

# Run container
echo ""
echo "4. Starting container..."
echo -e "${YELLOW}Container will run on http://localhost:7860${NC}"
echo -e "${YELLOW}Press Ctrl+C to stop${NC}"
echo ""

docker run --name cybersecurity-app-test -p 7860:7860 cybersecurity-app
