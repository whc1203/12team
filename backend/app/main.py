"""
Table Order Service - Main Application Entry Point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.middleware.logging_middleware import LoggingMiddleware
from app.middleware.error_handler import ErrorHandlerMiddleware
from app.api.customer import auth as customer_auth, menu as customer_menu, order as customer_order
from app.api.admin import auth as admin_auth, order as admin_order, table as admin_table, menu as admin_menu, sse as admin_sse

app = FastAPI(
    title="Table Order Service API",
    description="소규모 매장을 위한 테이블 주문 서비스",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://example.com"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "PATCH"],
    allow_headers=["*"],
)

# Custom Middleware
app.add_middleware(LoggingMiddleware)
app.add_middleware(ErrorHandlerMiddleware)

# Customer API Routes
app.include_router(customer_auth.router, prefix="/api/customer/auth", tags=["Customer Auth"])
app.include_router(customer_menu.router, prefix="/api/customer/menus", tags=["Customer Menu"])
app.include_router(customer_order.router, prefix="/api/customer/orders", tags=["Customer Order"])

# Admin API Routes
app.include_router(admin_auth.router, prefix="/api/admin/auth", tags=["Admin Auth"])
app.include_router(admin_order.router, prefix="/api/admin/orders", tags=["Admin Order"])
app.include_router(admin_table.router, prefix="/api/admin/tables", tags=["Admin Table"])
app.include_router(admin_menu.router, prefix="/api/admin/menus", tags=["Admin Menu"])
app.include_router(admin_sse.router, prefix="/api/admin/orders", tags=["Admin SSE"])

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "table-order-service",
        "version": "1.0.0"
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Table Order Service API",
        "docs": "/docs",
        "health": "/health"
    }
