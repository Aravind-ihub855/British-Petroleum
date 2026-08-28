from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.auth import router as auth_router
from app.routes.data import router as data_router
from app.core.database import users_collection
from app.core.security import get_password_hash
from datetime import datetime

app = FastAPI(title="BP Auth API", version="1.0.0")

# CORS Middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(auth_router)
app.include_router(data_router)

@app.on_event("startup")
async def seed_users():
    default_accounts = [
        {
            "name": "BP Super Admin",
            "email": "superadmin@gmail.com",
            "password": "Superadmin@1234",
            "role": "super admin",
            "storeId": None,
            "region": None,
        },
        {
            "name": "Store Manager BP",
            "email": "storemanager@gmail.com",
            "password": "Storemanager@1234",
            "role": "store manager",
            "storeId": "BP-CHI-1025",
            "region": "North",
        },
        {
            "name": "Vendor Manager BP",
            "email": "vendormanager@gmail.com",
            "password": "Vendormanager@1234",
            "role": "vendor manager",
            "storeId": None,
            "region": "North",
        },
    ]

    for acc in default_accounts:
        existing = await users_collection.find_one({"email": acc["email"]})
        hashed_pwd = get_password_hash(acc["password"])
        if not existing:
            await users_collection.insert_one({
                "name": acc["name"],
                "email": acc["email"],
                "role": acc["role"],
                "storeId": acc["storeId"],
                "region": acc["region"],
                "hashed_password": hashed_pwd,
                "created_at": datetime.utcnow()
            })
            print(f"Seeded user: {acc['email']} ({acc['role']})")
        else:
            # Update password and role in case it changed
            await users_collection.update_one(
                {"_id": existing["_id"]},
                {"$set": {
                    "name": acc["name"],
                    "role": acc["role"],
                    "storeId": acc["storeId"],
                    "region": acc["region"],
                    "hashed_password": hashed_pwd
                }}
            )
            print(f"Ensured user: {acc['email']} ({acc['role']})")

@app.get("/")
def read_root():
    return {"message": "Welcome to the BP Authentication API"}
