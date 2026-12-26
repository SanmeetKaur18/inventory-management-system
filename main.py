from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from database import get_connection

app = FastAPI()

products = []


class Product(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)


@app.get("/")
def home():
    return {"message": "Welcome to Inventory Management System!"}


@app.post("/products")
def add_product(product: Product):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO products (name, price, quantity)
            VALUES (%s, %s, %s)
            RETURNING id, name, price, quantity
            """,
            (product.name, product.price, product.quantity)
        )

        new_product = cursor.fetchone()
        conn.commit()

        return {
            "message": "Product added successfully",
            "product": new_product
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to add product"
        )

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

@app.get("/products")
def get_products():
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()

        products = []

        for row in rows:
            product = {
                "id": row[0],
                "name": row[1],
                "price": float(row[2]),
                "quantity": row[3]
            }
            products.append(product)

        return {"products": products}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to fetch products"
        )

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: Product):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE products
            SET name = %s, price = %s, quantity = %s
            WHERE id = %s
            RETURNING id, name, price, quantity
            """,
            (
                updated_product.name,
                updated_product.price,
                updated_product.quantity,
                product_id
            )
        )

        updated_record = cursor.fetchone()
        conn.commit()

        if updated_record is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        return {
            "message": "Product updated successfully",
            "product": {
                "id": updated_record[0],
                "name": updated_record[1],
                "price": float(updated_record[2]),
                "quantity": updated_record[3]
            }
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to update product"
        )

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM products
            WHERE id = %s
            RETURNING id
            """,
            (product_id,)
        )

        deleted_product = cursor.fetchone()
        conn.commit()

        if deleted_product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found"
            )

        return {
            "message": "Product deleted successfully"
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete product"
        )

    finally:
        if cursor is not None:
            cursor.close()

        if conn is not None:
            conn.close()