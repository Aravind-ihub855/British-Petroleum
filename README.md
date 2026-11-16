# BP Inventory Dashboard — Backend

The backend is a FastAPI service that provides authentication and dashboard data backed by MongoDB. The Next.js frontend uses this API. The React + Vite frontend is a separate demo that uses local JSON data and does not require this backend.

## Related repositories

- Backend: [British-Petroleum_BE](https://github.com/Aravind-ihub855/British-Petroleum_BE.git)
- React frontend: [BP_FE_React](https://github.com/ProductFactory-01/BP_FE_React.git)
- Next.js frontend: [British_Petroleum_FE](https://github.com/ProductFactory-01/British_Petroleum_FE.git)

## Requirements

- Python 3.11 or newer
- MongoDB

## Configure and run locally

From this directory, create and activate a virtual environment, then install dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file in this directory:

```dotenv
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=BP
JWT_SECRET_KEY=replace-with-a-long-random-secret
```

Start the API from this directory:

```powershell
uvicorn app.main:app --reload
```

The API is available at [http://localhost:8000](http://localhost:8000), with interactive API documentation at [http://localhost:8000/docs](http://localhost:8000/docs).

The backend creates or updates built-in demo user accounts when it starts. These accounts and the example configuration are for local development only; use secure credentials and a private JWT key in any deployed environment.

## Sample dashboard data

The API reads dashboard data from MongoDB collections including `stores`, `vendors`, `products`, `inventory`, `purchase_orders`, `vendor_issues`, and `recommendations`.

To generate sample data in a disposable development database, run:

```powershell
python seeding.py
```

**Warning:** `seeding.py` drops and recreates the dashboard data collections. Do not run it against a database containing data you need to keep.

## Connecting the Next.js frontend

The Next.js app defaults to `http://localhost:8000`. Configure `NEXT_PUBLIC_API_URL` in `Frontend/frontend/.env.local` if the backend uses another URL. See [the Next.js frontend README](../Frontend/frontend/README.md) for its setup instructions.

Keep `.env` private and do not commit credentials or secrets.
