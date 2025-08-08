# 🐳 Docker Deployment Guide - Enterprise Options Trading Platform

## 📋 **Prerequisites**

### **1. Install Docker Desktop**
- Download from: https://www.docker.com/products/docker-desktop/
- Install Docker Desktop for Windows
- Start Docker Desktop (look for whale icon in system tray)
- Verify installation: `docker --version`

### **2. Verify Docker is Running**
```bash
# Check Docker version
docker --version

# Check Docker Compose version
docker-compose --version

# Test Docker is working
docker run hello-world
```

## 🚀 **Quick Start with Docker Compose**

### **1. Start All Services**
```bash
# Build and start all services (database, backend, frontend)
docker-compose up --build

# Or run in background
docker-compose up --build -d
```

### **2. Access the Application**
- **Frontend (Streamlit)**: http://localhost:8501
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Database**: localhost:5432 (PostgreSQL)
- **Redis Cache**: localhost:6379

### **3. Stop Services**
```bash
# Stop all services
docker-compose down

# Stop and remove volumes (clean slate)
docker-compose down -v
```

## 🔧 **Manual Docker Build**

### **1. Build the Image**
```bash
# Build the Docker image
docker build -t enterprise-trading-platform .

# Check the built image
docker images
```

### **2. Run Individual Services**

#### **Backend Only**
```bash
docker run -p 8000:8000 \
  -e DATABASE_URL=sqlite:///./trading_platform.db \
  enterprise-trading-platform \
  uvicorn app.main:app --host 0.0.0.0 --port 8000
```

#### **Frontend Only**
```bash
docker run -p 8501:8501 \
  enterprise-trading-platform \
  streamlit run ui/enterprise_app.py --server.port 8501 --server.address 0.0.0.0
```

## 🗄️ **Database Setup**

### **1. PostgreSQL with Docker**
```bash
# Run PostgreSQL container
docker run -d \
  --name trading-db \
  -e POSTGRES_DB=trading_platform \
  -e POSTGRES_USER=trading_user \
  -e POSTGRES_PASSWORD=trading_password \
  -p 5432:5432 \
  postgres:15

# Connect to database
docker exec -it trading-db psql -U trading_user -d trading_platform
```

### **2. Redis Cache**
```bash
# Run Redis container
docker run -d \
  --name trading-redis \
  -p 6379:6379 \
  redis:7-alpine

# Test Redis connection
docker exec -it trading-redis redis-cli ping
```

## 🔍 **Health Checks and Monitoring**

### **1. Check Service Health**
```bash
# Check all services status
docker-compose ps

# Check logs
docker-compose logs backend
docker-compose logs frontend
docker-compose logs db
docker-compose logs redis

# Follow logs in real-time
docker-compose logs -f
```

### **2. Service Health Endpoints**
```bash
# Backend health check
curl http://localhost:8000/health

# Database health check
curl http://localhost:8000/api/v1/health

# Check API documentation
curl http://localhost:8000/docs
```

## 🔧 **Development Mode**

### **1. Development with Volume Mounts**
```yaml
# docker-compose.dev.yml
version: '3.8'
services:
  backend:
    build: .
    volumes:
      - .:/app
      - /app/__pycache__
    environment:
      - RELOAD=true
    command: ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
  
  frontend:
    build: .
    volumes:
      - .:/app
    command: ["streamlit", "run", "ui/enterprise_app.py", "--server.port", "8501", "--server.address", "0.0.0.0"]
```

### **2. Run Development Mode**
```bash
# Use development compose file
docker-compose -f docker-compose.dev.yml up --build
```

## 🚀 **Production Deployment**

### **1. Environment Variables**
Create `.env` file:
```bash
# Database
DATABASE_URL=postgresql://trading_user:secure_password@db:5432/trading_platform

# Redis
REDIS_URL=redis://redis:6379

# Security
SECRET_KEY=your-very-secure-secret-key-here
JWT_SECRET_KEY=another-secure-key-for-jwt

# API Keys (if using external services)
ALPHA_VANTAGE_API_KEY=your_api_key
YAHOO_FINANCE_API_KEY=your_api_key
```

### **2. Production Docker Compose**
```yaml
# docker-compose.prod.yml
version: '3.8'
services:
  backend:
    build: .
    environment:
      - ENV=production
      - DEBUG=false
    restart: unless-stopped
    
  frontend:
    build: .
    restart: unless-stopped
    
  db:
    image: postgres:15
    restart: unless-stopped
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=trading_platform
      - POSTGRES_USER=trading_user
      - POSTGRES_PASSWORD=secure_production_password
```

### **3. Deploy to Production**
```bash
# Deploy with production settings
docker-compose -f docker-compose.prod.yml up --build -d

# Scale services if needed
docker-compose -f docker-compose.prod.yml up --scale backend=3 --scale frontend=2
```

## 🔒 **Security Considerations**

### **1. Production Security**
- Change default passwords
- Use environment variables for secrets
- Enable SSL/TLS
- Use non-root user in containers
- Regular security updates

### **2. Network Security**
```yaml
# Custom network for isolation
networks:
  trading-network:
    driver: bridge

services:
  backend:
    networks:
      - trading-network
  frontend:
    networks:
      - trading-network
  db:
    networks:
      - trading-network
```

## 📊 **Performance Optimization**

### **1. Multi-stage Build**
```dockerfile
# Multi-stage Dockerfile for smaller images
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
ENV PATH=/root/.local/bin:$PATH
```

### **2. Resource Limits**
```yaml
services:
  backend:
    deploy:
      resources:
        limits:
          cpus: '2.0'
          memory: 2G
        reservations:
          cpus: '1.0'
          memory: 1G
```

## 🐛 **Troubleshooting**

### **1. Common Issues**

#### **Port Already in Use**
```bash
# Find process using port
netstat -ano | findstr :8000
netstat -ano | findstr :8501

# Kill process
taskkill /PID <PID> /F
```

#### **Docker Build Fails**
```bash
# Clean Docker cache
docker system prune -a

# Rebuild without cache
docker-compose build --no-cache
```

#### **Database Connection Issues**
```bash
# Check database logs
docker-compose logs db

# Test database connection
docker exec -it trading-db pg_isready -U trading_user
```

### **2. Debug Mode**
```bash
# Run with debug output
docker-compose --verbose up

# Inspect container
docker exec -it <container_name> /bin/bash

# Check environment variables
docker exec -it <container_name> env
```

## 📈 **Monitoring and Logs**

### **1. Log Management**
```bash
# View logs
docker-compose logs --tail=100 backend
docker-compose logs --since="2h" frontend

# Export logs
docker-compose logs > application.log
```

### **2. Resource Monitoring**
```bash
# Monitor resource usage
docker stats

# Check container health
docker inspect <container_name> | grep Health -A 10
```

## 🚀 **CI/CD Integration**

### **1. GitHub Actions Example**
```yaml
name: Deploy to Production
on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Build and Deploy
        run: |
          docker-compose -f docker-compose.prod.yml build
          docker-compose -f docker-compose.prod.yml up -d
```

## 💡 **Best Practices**

### **1. Container Optimization**
- Use specific base image versions
- Minimize layers in Dockerfile
- Use .dockerignore file
- Run as non-root user
- Use multi-stage builds

### **2. Data Persistence**
- Use named volumes for databases
- Backup volumes regularly
- Use bind mounts for development only

### **3. Service Communication**
- Use Docker networks for service isolation
- Use environment variables for configuration
- Implement proper health checks
- Use restart policies

## 🎯 **Ready for Production**

This Docker setup provides:
- ✅ **Scalable Architecture**: Separate services for frontend, backend, database
- ✅ **Security**: Non-root user, isolated networks, environment variables
- ✅ **Monitoring**: Health checks, logging, resource monitoring
- ✅ **Development**: Hot reload, volume mounts, debug mode
- ✅ **Production**: Optimized builds, resource limits, restart policies

**Perfect for**: Development, testing, staging, and production deployment of the Enterprise Options Trading Platform!
