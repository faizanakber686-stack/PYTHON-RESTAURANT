import streamlit as st
import random
from datetime import datetime

# ---------------------- PAGE CONFIG ----------------------
st.set_page_config(
    page_title="🍽 Python Restaurant",
    page_icon="🍴",
    layout="wide"
)

# ---------------------- CUSTOM CSS FOR COMPACT LAYOUT ----------------------
st.markdown("""
<style>
    .main {
        background-color: #0d0d0d;
            
        color: #ffffff !important;
    
    }
    

    .stButton>button, .stTabs [aria-selected="true"] {
    color: #000000 !important;
    }
    .stApp {
        background-color: #121212;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 40px;
        white-space: pre-wrap;
        background-color: #1a1a1a;
        border-radius: 4px 4px 0px 0px;
        padding: 8px 12px;
        font-size: 14px;
        color: #ffffff;
    }
    .stTabs [aria-selected="true"] {
        background-color: #ffd700;
        color: #000000;
        font-weight: bold;
    }
    .stButton>button {
        background-color: #ffd700;
        color: #000000;
        border: none;
        padding: 8px 20px;
        border-radius: 4px;
        font-weight: bold;
        font-size: 14px;
    }
    .stButton>button:hover {
        background-color: #ffed4a;
        color: #000000;
    }
    .menu-item {
        background-color: #1a1a1a;
        padding: 12px;
        border-radius: 6px;
        border: 1px solid #333333;
        margin-bottom: 8px;
    }
    .menu-item:hover {
        border-color: #ffd700;
    }
    .quantity-controls {
        display: flex;
        align-items: center;
        gap: 8px;
        margin-top: 8px;
    }
    .section-header {
        color: #ffd700;
        border-bottom: 2px solid #ffd700;
        padding-bottom: 8px;
        margin-bottom: 15px;
        font-size: 18px;
    }
    .bill-container {
        background-color: #1a1a1a;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #333333;
        font-family: monospace;
        color: #ffd700;
        font-size: 13px;
    }
    .order-summary {
        background-color: #1a1a1a;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #333333;
        margin-bottom: 15px;
    }
    .compact-number-input {
        max-width: 80px;
    }
    .menu-category {
        margin-bottom: 5px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------- MENU DATA ----------------------
menus = {
    "Veg": [
        ("Bhindi Masala", 200), ("Gobi Curry", 200), ("Baingan Bharta", 200),
        ("Dal Makhni", 300), ("Paneer Butter Masala", 440), ("Dall Mass", 250),
        ("Malai Kofta", 400), ("Thorii", 200), ("Alo palak", 200), ("Chana Dall", 200)
    ],
    "Non-Veg": [
        ("Chicken Tikka", 950), ("Mutton Karahi", 4000), ("Fish Fry", 1000),
        ("Beef Biryani", 600), ("Chicken Handi", 2300), ("Lamb Mandi", 4000),
        ("Desi Chicken", 3500), ("Dumpukt", 4400), ("Beef Koffta", 4000), ("Chanki", 2000)
    ],
    "Fast Food": [
        ("Beef Burger", 650), ("Zinger Burger", 600), ("Club Sandwich", 350),
        ("Large Pizza", 1200), ("Small Pizza", 400), ("Medium Pizza", 800),
        ("Mayo Fries", 200), ("Mayo Roll", 300), ("Zinger Roll", 300), ("Broast 6", 1000)
    ],
    "Drinks": [
        ("Coca Cola", 100), ("Sprite", 110), ("Fanta", 120), ("Pepsi", 110), ("Lassi", 150)
    ],
    "Dessert": [
        ("Chocolate Lava Cake", 700), ("Cheesecake", 700), ("Kunafa", 1000),
        ("Kheer", 700), ("Gulab Jamun (6 pcs)", 700), ("Halva", 500), ("Ice Cream", 500)
    ],
}

# ---------------------- FUNCTIONS ----------------------
def calculate_discount(total):
    if total > 10000:
        return 0.15
    elif total > 5000:
        return 0.09
    elif total > 3000:
        return 0.06
    elif total > 2000:
        return 0.03
    else:
        return 0.00

def generate_bill_text(customer_name, orders, payment_details):
    now = datetime.now()
    bill_no = random.randint(1000, 9999)
    lines = []
    lines.append("========== PYTHON RESTAURANT ==========")
    lines.append(f"Bill No: #{bill_no}")
    lines.append(f"Customer Name: {customer_name}")
    lines.append(now.strftime("Date: %Y-%m-%d  Time: %H:%M:%S"))
    lines.append("--------------------------------------")

    total = 0
    for name, price, quantity in orders:
        item_total = price * quantity
        lines.append(f"{name:25} {quantity:2} x Rs.{price:5} = Rs.{item_total:7}")
        total += item_total

    discount_rate = calculate_discount(total)
    discount = total * discount_rate
    if discount > 0:
        lines.append("--------------------------------------")
        lines.append(f"Discount ({discount_rate*100:.0f}%): -Rs.{discount:.2f}")

    tax = (total - discount) * 0.10
    grand_total = (total - discount) + tax
    lines.append("--------------------------------------")
    lines.append(f"Subtotal: Rs.{total:.2f}")
    lines.append(f"Tax (10%): Rs.{tax:.2f}")
    lines.append(f"Total: Rs.{grand_total:.2f}")
    lines.append("--------------------------------------")
    lines.append(f"Payment Method: {payment_details}")
    lines.append("======================================")
    lines.append(" THANK YOU! Enjoy your meal 🍽")
    lines.append("======================================")

    return "\n".join(lines), grand_total

def create_menu_item(category, item_name, price, key_suffix):
    """Create a compact menu item with quantity controls"""
    with st.container():
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"{item_name}")
        with col2:
            st.write(f"*Rs.{price}*")
        with col3:
            current_qty = st.session_state.orders.get(item_name, 0)
            new_qty = st.number_input(
                f"Qty",
                min_value=0,
                max_value=20,
                value=current_qty,
                key=f"{key_suffix}_{item_name}",
                label_visibility="collapsed"
            )
            if new_qty != current_qty:
                if new_qty > 0:
                    st.session_state.orders[item_name] = new_qty
                elif item_name in st.session_state.orders:
                    del st.session_state.orders[item_name]
                st.rerun()

# ---------------------- SESSION STATE INITIALIZATION ----------------------
if 'orders' not in st.session_state:
    st.session_state.orders = {}

# ---------------------- UI LAYOUT ----------------------
st.markdown("<h1 style='color: #ffd700; text-align: center; margin-bottom: 10px;'>🍴 Python Restaurant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #cccccc; margin-bottom: 30px;'>Select your items and generate a bill instantly.</p>", unsafe_allow_html=True)

# Main layout with two columns
col1, col2 = st.columns([2, 1])

with col1:
    # Customer Information
    with st.container():
        st.markdown("<div class='section-header'>Customer Information</div>", unsafe_allow_html=True)
        customer_col1, customer_col2 = st.columns(2)
        with customer_col1:
            customer_name = st.text_input("Customer Name", placeholder="Enter your name", value="Guest", key="customer_name")
        with customer_col2:
            payment_method = st.radio("Payment Method", ["Cash", "Card", "Online"], horizontal=True, key="payment_method")
            payment_info = st.text_input("Payment Details", placeholder="Card/Txn details (optional)", key="payment_info")

    # Menu Selection
    st.markdown("<div class='section-header'>Menu Selection</div>", unsafe_allow_html=True)
    
    # Create tabs for different menu categories
    tabs = st.tabs(["🥦 Veg", "🍗 Non-Veg", "🍔 Fast Food", "🥤 Drinks", "🍰 Dessert"])
    
    # Veg Menu
    with tabs[0]:
        st.subheader("🥦 Vegetarian Dishes")
        for item_name, price in menus["Veg"]:
            create_menu_item("Veg", item_name, price, "veg")
    
    # Non-Veg Menu
    with tabs[1]:
        st.subheader("🍗 Non-Vegetarian Dishes")
        for item_name, price in menus["Non-Veg"]:
            create_menu_item("Non-Veg", item_name, price, "nonveg")
    
    # Fast Food
    with tabs[2]:
        st.subheader("🍔 Fast Food")
        for item_name, price in menus["Fast Food"]:
            create_menu_item("Fast Food", item_name, price, "fastfood")
    
    # Drinks
    with tabs[3]:
        st.subheader("🥤 Beverages")
        for item_name, price in menus["Drinks"]:
            create_menu_item("Drinks", item_name, price, "drinks")
    
    # Dessert
    with tabs[4]:
        st.subheader("🍰 Desserts")
        for item_name, price in menus["Dessert"]:
            create_menu_item("Dessert", item_name, price, "dessert")

with col2:
    # Order Summary Section
    st.markdown("<div class='section-header'>Order Summary</div>", unsafe_allow_html=True)
    
    if st.session_state.orders:
        with st.container():
            st.markdown("<div class='order-summary'>", unsafe_allow_html=True)
            st.write("*Selected Items:*")
            
            order_items = []
            total_amount = 0
            
            for item_name, quantity in st.session_state.orders.items():
                # Find the price for this item
                price = None
                for category in menus.values():
                    for name, pr in category:
                        if name == item_name:
                            price = pr
                            break
                    if price is not None:
                        break
                
                if price is not None and quantity > 0:
                    item_total = price * quantity
                    order_items.append((item_name, price, quantity))
                    total_amount += item_total
                    st.write(f"• {item_name}")
                    st.write(f"  {quantity} x Rs.{price} = *Rs.{item_total}*")
                    st.markdown("---")
            
            st.write(f"### Current Total: Rs.{total_amount:.2f}")
            st.markdown("</div>", unsafe_allow_html=True)
            
            # Generate Bill Button
            generate_btn = st.button("🍴 Generate Bill", use_container_width=True, type="primary")
            
            if generate_btn:
                # Prepare order data
                order_data = []
                for item_name, quantity in st.session_state.orders.items():
                    if quantity > 0:
                        # Find the price for this item
                        price = None
                        for category in menus.values():
                            for name, pr in category:
                                if name == item_name:
                                    price = pr
                                    break
                            if price is not None:
                                break
                        if price is not None:
                            order_data.append((item_name, price, quantity))
                
                payment_details = payment_method
                if payment_info:
                    payment_details += f" ({payment_info})"
                
                bill_text, grand_total = generate_bill_text(customer_name, order_data, payment_details)
                
                # Display Bill
                st.markdown("<div class='section-header'>Generated Bill</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='bill-container'>{bill_text.replace(chr(10), '<br>')}</div>", unsafe_allow_html=True)
                
                # Download Button
                filename = f"bill_{customer_name.replace(' ', '')}_{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"
                st.download_button(
                    label="📥 Download Bill",
                    data=bill_text,
                    file_name=filename,
                    mime="text/plain",
                    use_container_width=True
                )
                
                # Success Message
                st.success(f"🎉 Bill generated successfully! Total Amount: Rs.{grand_total:.2f}")
    
    else:
        st.info("🛒 No items selected yet. Please select items from the menu tabs.")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #ffd700;'>Thank you for choosing Python Restaurant! 🍽</p>", unsafe_allow_html=True)

# Clear Cart Button
if st.session_state.orders:
    if st.button("🗑 Clear All Items", use_container_width=True):
        st.session_state.orders = {}
        st.rerun()
