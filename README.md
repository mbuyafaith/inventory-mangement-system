# Inventory Management System — Zawadi Mini Mart, Ruiru

Client project by Faith Mbuya for a small shop in Ruiru.

## Client Request
> "I keep running out of stock and I don't know what is selling. I also lose money because some products expire. Can you make me something simple to track my stock?"

## What I Built
A Python + Excel system that:
1. Loads shop inventory from CSV
2. Calculates total stock value and expected profit
3. Alerts LOW STOCK (less than 10 items) — tells owner what to reorder and from which supplier
4. Alerts EXPIRY (expires in next 30 days) — tells owner what to sell first to avoid loss
5. Groups stock by category
6. Exports a weekly report to Excel for the owner

## Key Findings For This Shop
- **Low Stock:** Milk, Bread, Eggs — need to reorder urgently
- **Expiring Soon:** Eggs, Bread, Milk — sell first, discount if needed
- **Highest Value Category:** Groceries

## How to Run
pip install -r requirements.txt
python inventory.py

## Tools Used
- Python + Pandas
- Excel
- CSV for data entry (shop owner can edit in Excel)

## What I Learned
- How to turn a real client problem into a simple solution
- How to use dates to calculate expiry
- How to give actionable alerts, not just numbers
- How to present a report a non-technical owner can understand

## Author
Faith Mbuya — Computer Science Professional
LinkedIn: linkedin.com/in/faith-mbuya | GitHub: github.com/mbuyafaith
