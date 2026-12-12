# QuantaSpec — Gadget Storefront & MCP AI Shopping Assistant

An AI-powered electronics storefront and shopping assistant built with **FastAPI**, **PostgreSQL (`pgvector`)**, **Google Gemini**, and the **Model Context Protocol (MCP)**.

## Links

- **GitHub Repository:** https://github.com/rid1004/QuantaSpec
- **Live Video:** https://drive.google.com/file/d/1kis68mXx_2caeVIoDkouQSYe03VkSuf8/view?usp=sharing
- **Live Swagger API Docs:** https://quantaspec.onrender.com/docs
- **Live UI:** https://quantaspec.onrender.com/

---

## What the Agent Does & Who It Is For

### Who It Is For
- **Shoppers & Customers:** People browsing electronics and gadgets who want natural-language product recommendations, budget filtering in BDT, side-by-side spec comparisons, in-stock alternatives, and instant answers about delivery, EMI, warranty, and return policies.
- **Store Admins & Editors:** Staff members managing product catalog items (create, update, archive) and uploading store knowledge/policy documents.
- **External AI Clients:** MCP-compatible clients (such as MCP Inspector or AI desktop tools) connecting over Streamable HTTP (`/mcp`) or `stdio` to invoke catalog tools, read product resources, and run comparison prompts.

### What the Agent Does
- **Grounded Product Discovery:** Uses Google Gemini with multi-round function calling (`search_products`, `get_product_details`, `compare_products`, `find_alternatives`, `search_policies`) to fetch real-time prices, specs, and stock directly from PostgreSQL instead of guessing.
- **Hybrid Knowledge Retrieval (RAG):** Combines PostgreSQL full-text keyword search and `pgvector` 768-dimensional semantic embeddings (`gemini-embedding-001`) using Reciprocal Rank Fusion (RRF) to answer policy and store-guideline questions.
- **MCP Integration:** Exposes the store's catalog tools, `quantaspec://products/{slug}` resources, and `compare_products` prompt template over both Streamable HTTP (`/mcp`) and `stdio`.

---

## Setup Steps

1. **Clone the Repository:** Clone the GitHub repository (`https://github.com/rid1004/QuantaSpec.git`) and navigate into the project root directory.
2. **Environment Configuration (`.env`):** Copy `.env.example` to `.env` and fill in your PostgreSQL connection string (`DATABASE_URL`), Google Gemini API key (`GEMINI_API_KEY`), Gemini model name (`GEMINI_MODEL`), and JWT signing secret (`JWT_SECRET`).
3. **Start with Docker:** Launch the PostgreSQL (`pgvector`) database and FastAPI application containers using Docker Compose.
4. **Run Database Migrations:** Apply the Alembic database migrations (`alembic upgrade head`) to create the tables, indexes, and `pgvector` extension.
5. **Seed Initial Data:** Run the database seed step to populate the initial product catalog and default user roles (`admin`, `editor`, `customer`).
6. **Ingest Knowledge Documents:** Run the knowledge ingestion step (`POST /api/v1/knowledge/ingest` or the ingestion script) to chunk store policies and generate 768-dimensional Gemini embeddings in `pgvector`.

---

## Endpoints & Example Requests

Base URL: `https://quantaspec.onrender.com`

### 1. Authentication (`POST /api/v1/auth/login`)

Logs in a user using form-encoded credentials and returns a Bearer JWT access token.

```bash
curl -X POST "[https://quantaspec.onrender.com/api/v1/auth/login](https://quantaspec.onrender.com/api/v1/auth/login)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin@gmail.com&password=your_password"
```

---

### 2. Product CRUD (`/api/v1/products`)

#### List Products (`GET /api/v1/products`)
```bash
curl -X GET "[https://quantaspec.onrender.com/api/v1/products](https://quantaspec.onrender.com/api/v1/products)"
```

#### Get Product by Slug (`GET /api/v1/products/{slug}`)
```bash
curl -X GET "[https://quantaspec.onrender.com/api/v1/products/asus-vivobook-15](https://quantaspec.onrender.com/api/v1/products/asus-vivobook-15)"
```

#### Create Product (`POST /api/v1/products` — Admin / Editor)
```bash
curl -X POST "[https://quantaspec.onrender.com/api/v1/products](https://quantaspec.onrender.com/api/v1/products)" \
  -H "Authorization: Bearer <YOUR_ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "ASUS Vivobook 15",
    "slug": "asus-vivobook-15",
    "brand": "ASUS",
    "category": "laptop",
    "price": 78500,
    "stock": 12,
    "warranty_months": 24,
    "description": "15.6-inch FHD everyday laptop with Intel Core i5 and 16GB RAM.",
    "specs": {
      "cpu": "Intel Core i5-1335U",
      "ram": "16GB DDR4",
      "storage": "512GB NVMe SSD"
    }
  }'
```

#### Update Product (`PATCH /api/v1/products/{slug}` — Admin / Editor)
```bash
curl -X PATCH "[https://quantaspec.onrender.com/api/v1/products/asus-vivobook-15](https://quantaspec.onrender.com/api/v1/products/asus-vivobook-15)" \
  -H "Authorization: Bearer <YOUR_ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{
    "price": 76000,
    "stock": 10
  }'
```

#### Archive Product (`DELETE /api/v1/products/{slug}` — Admin)
```bash
curl -X DELETE "[https://quantaspec.onrender.com/api/v1/products/asus-vivobook-15](https://quantaspec.onrender.com/api/v1/products/asus-vivobook-15)" \
  -H "Authorization: Bearer <YOUR_ACCESS_TOKEN>"
```

---

### 3. AI Shopping Chat (`POST /api/v1/chat`)

Sends a user message and optional conversation history to the Gemini shopping assistant, which invokes catalog/policy tools and returns the reply along with executed `tool_calls`.

```bash
curl -X POST "[https://quantaspec.onrender.com/api/v1/chat](https://quantaspec.onrender.com/api/v1/chat)" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Show me laptops under 150000 BDT and explain your warranty policy.",
    "history": []
  }'
```
````[cite: 4]