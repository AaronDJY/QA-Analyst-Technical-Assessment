# Part 2: Basic API Testing

Author: Junyan Dai  
Language: Python  
Frameworks: `pytest`, `requests`

---

## Overview

This part demonstrates basic REST API testing using Python.  
The goal is to validate common HTTP operations (GET, POST, and error handling)  
against a public mock API, [JSONPlaceholder](https://jsonplaceholder.typicode.com).

Each test checks both **status codes** and **response structure**,  
showing an understanding of QA automation fundamentals.

---

## Test Cases

### 1. GET /users/1

- **Purpose:** Validate a successful request for an existing user
- **Checks:**
  - HTTP 200 status code
  - Response contains required fields: `id`, `name`, `email`

### 2. POST /posts

- **Purpose:** Validate creating a new post
- **Checks:**
  - HTTP 201 status code
  - Response JSON echoes the sent fields
  - Response contains a generated `id`

### 3. GET /users/999

- **Purpose:** Validate proper handling of invalid resources
- **Checks:**
  - HTTP 404 status code

---

## How to Run

### 1. Install Dependencies

```bash
pip install pytest requests

pytest -v
```
