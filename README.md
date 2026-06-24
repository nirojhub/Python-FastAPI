# Python-FastAPI

[![License: MIT](https://shields.io)](https://opensource.org)

FastAPI concepts including routing, data validation with Pydantic, CRUD operations, and file-based persistence.

## Install dependencies:

```bash
pip install "fastapi[standard]"
```

## Running the API

Start the development server:

```bash
fastapi dev main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once running, visit:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

| Method | Endpoint                  | Description          |
| ------ | ------------------------- | -------------------- |
| GET    | `/api/v1/health`          | Health check         |
| GET    | `/api/v1/issues`          | Get all issues       |
| GET    | `/api/v1/issues/{id}`     | Get issue by ID      |
| POST   | `/api/v1/issues`          | Create a new issue   |
| PUT    | `/api/v1/issues/{id}`     | Update an issue      |
| DELETE | `/api/v1/issues/{id}`     | Delete an issue      |


## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

Copyright (c) 2026 **Niroj Kumar Sahoo**