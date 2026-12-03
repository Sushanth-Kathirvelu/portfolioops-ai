from fastapi import FastAPI

from app.api.invoices import router as invoice_router

app = FastAPI(
    title="PortfolioOps AI",
    description="AI-powered business operations and automation platform",
    version="0.1.0"
)


app.include_router(invoice_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to PortfolioOps AI"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


