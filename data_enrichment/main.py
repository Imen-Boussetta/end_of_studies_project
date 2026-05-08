from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import Response
from pydantic.v1 import BaseModel

app = FastAPI()

class ProductData(BaseModel):
    product_id: str
    title: str | None = None
    description: str | None = None
    brand: str | None = None
    product_type: str | None = None
    google_product_category: str | None = None
    color: str | None = None
    material: str | None = None
    size: str | None = None
    gender: str | None = None
    age_group: str | None = None
    language: str = "en"

class EnrichmentRequest(BaseModel):
    product: ProductData
    target_locales: list[str] = []
    fields_to_enrich: list[str] = ["description"]

class FieldEnrichment(BaseModel):
    field: str
    old_value: str | None = None
    new_value: str | None = None
    operation: str
    confidence: float
    source_attributes: list[str]

class EnrichmentResponse(BaseModel):
    product_id: str
    status: str
    enriched_fields: list[FieldEnrichment]
    warnings: list[str]

@app.post("/enrich", response_model=EnrichmentResponse)
def enrichProduct(request: EnrichmentRequest):
    try:
        enriched_payload = {
            "product": request.product.dict(),
            "target_locales": request.target_locales,
            "fields_to_enrich": request.fields_to_enrich,
        }
        return EnrichmentResponse(
            product_id=request.product.product_id,
            status="success",
            enriched_fields=[],
            warnings=[]
        )
    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))
    

class ValidationResponse(BaseModel):
    is_valid: bool
    message: str
    score: float
    details: dict


class ValidationRequest(BaseModel):
    user_id: str
    enriched_data: dict

    
@app.post("/validate", response_model=ValidationResponse)
def validateProduct(request: ValidationRequest):
    try:
        # Dummy validation logic (replace with actual validation)
        is_valid = True  # Assume the product is valid for demonstration
        score = 0.95  # Dummy score
        details = {"reason": "Validation passed successfully."}
        
        return ValidationResponse(
            is_valid=is_valid,
            message="Validation completed",
            score=score,
            details=details
        )
    except Exception as e:
        raise HTTPException(status_code=422, detail=str(e))