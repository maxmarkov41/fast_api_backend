```Deadline for task submission is 4th June
If you guys have already created repo for frontend task , create a backend folder in that and start completing the task , if not then create a separate repo for it .

PPT : https://canva.link/1d64qaisp89esum

Task: Build an E-Commerce Backend using FastAPI
Requirements:

Create APIs for the following modules:

1. Products

• GET /products
• GET /products/{id}
• POST /products
• PUT /products/{id}
• DELETE /products/{id}

2. Categories

• GET /categories
• POST /categories

3. Cart

• GET /cart
• POST /cart/add/{product_id}
• DELETE /cart/remove/{product_id}

4. Orders

• POST /orders
• GET /orders
• GET /orders/{id}

5. Extra Requirements

• Handle invalid product IDs
• Store data using Python lists/dictionaries
• Test all APIs using Swagger Docs

Bonus:

• Instead of using Python lists/dictionaries, try integrating a database.
• You can get a free PostgreSQL database URL from Neon (neon.tech)
```

## Stuff
- Kinda messed up the deadline sorry
- I do have a frontend website, but rightnot, making a new repo is easier, i'll combine them later
- db.json is mock data that was generated using AI ,the disadvantage of using json is that "appending things into it is hard" (see: https://stackoverflow.com/questions/12994442/how-to-append-data-to-a-json-file)
- to avoid repetition, i added optional tag in the product class, this means that we can create null products with no name, nome category or no price, same with category
