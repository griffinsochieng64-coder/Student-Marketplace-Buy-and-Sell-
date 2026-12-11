# ICB 3215 Group 8 - Student Marketplace (Buy and Sell)

## Project Description
A web application where JOOUST students browse about 10,000 items by department and price, post a new item for sale through a validated form, and save items to a wishlist. Built with HTML, CSS, JavaScript, the DOM, JSON and localStorage.

## Features
- 10,000 items in `data/items.json`, loaded with `fetch()` and shown with the DOM
- Search, department buttons, price filter and sort, with a "Load more items" button
- Sell form checked with JavaScript, with clear error messages
- Posted items and wishlist saved with localStorage (they stay after a refresh)
- One shared menu and one CSS file, working on phone and laptop

## How to run
1. Run `python gen_items.py` once (creates `data/items.json`). Skip this if the file already exists.
2. `fetch()` needs a server: run `python -m http.server 8000` in this folder, then open http://localhost:8000 (or use VS Code Live Server).

## Structure
index.html, sell.html, wishlist.html, css/style.css, js/common.js, js/browse.js, js/sell.js, js/wishlist.js, data/items.json, gen_items.py

## Screenshots
![Browse page](screenshots/browse.png)
![Phone view](screenshots/browse-phone.png)
![Sell form](screenshots/sell.png)

## Members
| Name | Reg No | Role | GitHub |
|---|---|---|---|
| | | | |
