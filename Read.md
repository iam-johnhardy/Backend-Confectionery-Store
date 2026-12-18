# Casthel Confectionery API

## Current backend status

The backend currently provides a welcome endpoint and health checks. Product and category models exist, but the store API routes still need to be created.

## Existing endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Welcome message and API status. |
| `GET` | `/health` | Basic service health check. |
| `GET` | `/health/database` | Checks the database connection. |

## API endpoints to create

Use `/api/v1` as the API prefix so that future changes can be introduced without breaking existing clients.

### Product catalog

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| `GET` | `/api/v1/products` | Public | List available cakes. Support filtering by `category_id`, `search`, `min_price`, and `max_price`, and pagination with `limit` and `offset`. |
| `GET` | `/api/v1/products/{product_id}` | Public | Return cake details, including price, image, availability, and description. |

### Categories

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| `GET` | `/api/v1/categories` | Public | List cake categories. |
| `GET` | `/api/v1/categories/{category_id}` | Public | Return category details and, if useful, its products. |

### Customer accounts (if customer accounts are needed)

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| `POST` | `/api/v1/auth/register` | Public | Create a customer account. |
| `POST` | `/api/v1/auth/login` | Public | Sign in and return an authentication token or establish a session. |

### Cart

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| `GET` | `/api/v1/cart` | Customer | Return the signed-in customer's current cart. |
| `POST` | `/api/v1/cart/items` | Customer | Add a product and quantity to the cart. |
| `PATCH` | `/api/v1/cart/items/{item_id}` | Customer | Change an item's quantity. |
| `DELETE` | `/api/v1/cart/items/{item_id}` | Customer | Remove an item from the cart. |

### Checkout, payments, and orders

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| `GET` | `/api/v1/delivery-options` | Public | Return delivery or pickup choices, fees, and service areas. |
| `POST` | `/api/v1/orders` | Customer | Create an order from the cart, including delivery or pickup details. Recheck prices and stock on the server when creating the order. |
| `GET` | `/api/v1/orders` | Customer | Return the signed-in customer's order history. |
| `GET` | `/api/v1/orders/{order_id}` | Order owner or admin | Return the order's details. |
| `GET` | `/api/v1/orders/{order_id}/status` | Order owner or admin | Return the order status, such as pending, paid, preparing, ready, dispatched, or completed. |
| `POST` | `/api/v1/payments/checkout-session` | Customer | Start a payment using the selected payment provider. |
| `POST` | `/api/v1/payments/webhook` | Payment provider | Receive and verify payment success or failure updates from the provider. |

### Admin management

All admin endpoints must require an admin role. They must not be available to ordinary customers.

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| `POST` | `/api/v1/admin/products` | Admin | Create a cake listing. |
| `PATCH` | `/api/v1/admin/products/{product_id}` | Admin | Update a listing, price, availability, or stock. |
| `DELETE` | `/api/v1/admin/products/{product_id}` | Admin | Remove or deactivate a listing. |
| `POST` | `/api/v1/admin/categories` | Admin | Create a category. |
| `PATCH` | `/api/v1/admin/categories/{category_id}` | Admin | Update a category. |
| `DELETE` | `/api/v1/admin/categories/{category_id}` | Admin | Remove a category only after deciding how to handle its products. |
| `GET` | `/api/v1/admin/orders` | Admin | List and filter all customer orders. |
| `PATCH` | `/api/v1/admin/orders/{order_id}/status` | Admin | Update an order's preparation or delivery status. |

## Suggested implementation order

1. Implement product and category list/detail endpoints.
2. Add customer authentication and cart endpoints if accounts or persistent carts are needed.
3. Implement order creation with server-side price and stock checks.
4. Add delivery or pickup options and payment integration.
5. Add admin endpoints for products, inventory, categories, and order management.

## Product data to consider

The current product model covers a basic catalog. Before implementing checkout, consider whether products need cake sizes or variants, customization options, and preparation lead times.

## Existing endpoint smoke checks

| URL | Expected result |
|---|---|
| `http://127.0.0.1:8000/` | Welcome message |
| `http://127.0.0.1:8000/health` | Healthy |
| `http://127.0.0.1:8000/health/database` | Connected |
