
import streamlit as st

st.set_page_config(
    page_title="SALAH STORE",
    page_icon="🛍️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}

.stApp {
    background-color: #f7f7f7;
}

.hero {
    background: #111111;
    color: white;
    padding: 45px 25px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 900;
}

.hero p {
    color: #cccccc;
    font-size: 17px;
}

.product-card {
    background: white;
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
}

.price {
    color: #111111;
    font-size: 22px;
    font-weight: 900;
}

.footer {
    background: #111111;
    color: white;
    text-align: center;
    padding: 20px;
    border-radius: 12px;
    margin-top: 35px;
}
</style>
""", unsafe_allow_html=True)


PRODUCTS = [
    {
        "id": 1,
        "name": "Urban Black Hoodie",
        "category": "Sweatshirts",
        "price": 4500,
        "image": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=700"
    },
    {
        "id": 2,
        "name": "Classic White T-Shirt",
        "category": "T-Shirts",
        "price": 2200,
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=700"
    },
    {
        "id": 3,
        "name": "Streetwear Jacket",
        "category": "Jackets",
        "price": 6500,
        "image": "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=700"
    },
    {
        "id": 4,
        "name": "Casual Outfit",
        "category": "Outfits",
        "price": 5200,
        "image": "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?w=700"
    },
    {
        "id": 5,
        "name": "Modern Sneakers",
        "category": "Shoes",
        "price": 7800,
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=700"
    },
    {
        "id": 6,
        "name": "Premium Shirt",
        "category": "Shirts",
        "price": 3500,
        "image": "https://images.unsplash.com/photo-1598033129183-c4f50c736f10?w=700"
    }
]

if "cart" not in st.session_state:
    st.session_state.cart = {}


def add_to_cart(product, size):
    key = str(product["id"]) + "_" + size

    if key in st.session_state.cart:
        st.session_state.cart[key]["quantity"] += 1
    else:
        st.session_state.cart[key] = {
            "name": product["name"],
            "price": product["price"],
            "size": size,
            "quantity": 1
        }


def remove_from_cart(key):
    if key in st.session_state.cart:
        del st.session_state.cart[key]


st.markdown("""
<div class="hero">
    <h1>SALAH STORE</h1>
    <p>YOUR STYLE. YOUR IDENTITY.</p>
    <p>Discover the latest fashion collection.</p>
</div>
""", unsafe_allow_html=True)


menu = st.radio(
    "Navigation",
    ["Home", "Shop", "Cart", "About"],
    horizontal=True
)

st.divider()


if menu == "Home":

    st.title("Welcome to SALAH STORE")

    st.subheader("Discover your next favorite outfit.")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=900",
            use_container_width=True
        )

    with col2:
        st.markdown("### Fashion made simple")
        st.write(
            "Explore our collection of modern clothing "
            "and find the style that suits you."
        )
        st.write("Quality fashion. Modern design. Great style.")

        if st.button("Explore collection", use_container_width=True):
            st.session_state.selected_menu = "Shop"
            st.rerun()

    st.subheader("Featured products")

    cols = st.columns(3)

    for index, product in enumerate(PRODUCTS[:3]):
        with cols[index]:
            st.image(product["image"], use_container_width=True)
            st.write("**" + product["name"] + "**")
            st.write(str(product["price"]) + " DZD")


elif menu == "Shop":

    st.title("Our Collection")
    st.write("Choose your favorite products.")

    category = st.selectbox(
        "Choose a category",
        ["All", "T-Shirts", "Sweatshirts", "Jackets", "Outfits", "Shoes", "Shirts"]
    )

    if category == "All":
        filtered_products = PRODUCTS
    else:
        filtered_products = [
            p for p in PRODUCTS if p["category"] == category
        ]

    cols = st.columns(3)

    for index, product in enumerate(filtered_products):

        with cols[index % 3]:

            st.image(product["image"], use_container_width=True)

            st.subheader(product["name"])

            st.markdown(
                '<p class="price">' + str(product["price"]) +
                ' DZD</p>',
                unsafe_allow_html=True
            )

            size = st.selectbox(
                "Size",
                ["S", "M", "L", "XL"],
                key="size_" + str(product["id"])
            )

            if st.button(
                "Add to cart",
                key="add_" + str(product["id"]),
                use_container_width=True
            ):
                add_to_cart(product, size)
                st.success("Product added to cart!")


elif menu == "Cart":

    st.title("Your Shopping Cart")

    if not st.session_state.cart:

        st.info("Your cart is empty. Visit the shop to add products.")

    else:

        total = 0

        for key, item in list(st.session_state.cart.items()):

            col1, col2, col3 = st.columns([3, 1, 1])

            with col1:
                st.write("**" + item["name"] + "**")
                st.write("Size: " + item["size"])

            with col2:
                st.write("Quantity: " + str(item["quantity"]))
                st.write(str(item["price"] * item["quantity"]) + " DZD")

            with col3:
                if st.button("Remove", key="remove_" + key):
                    remove_from_cart(key)
                    st.rerun()

            total += item["price"] * item["quantity"]

            st.divider()

        st.subheader("Total: " + str(total) + " DZD")

        if st.button("Clear cart"):
            st.session_state.cart = {}
            st.rerun()

        st.subheader("Place your order")

        with st.form("order_form"):

            customer_name = st.text_input("Full name")

            phone = st.text_input("Phone number")

            wilaya = st.selectbox(
                "Wilaya",
                [
                    "Alger", "Blida", "Tipaza", "Boumerdes",
                    "Oran", "Constantine", "Other"
                ]
            )

            address = st.text_area("Delivery address")

            delivery = st.selectbox(
                "Delivery company",
                [
                    "Yalidine",
                    "ZR Express",
                    "Maystro Delivery"
                ]
            )

            payment = st.selectbox(
                "Payment method",
                ["Cash on delivery"]
            )

            submitted = st.form_submit_button(
                "Confirm order",
                use_container_width=True
            )

            if submitted:

                if not customer_name or not phone or not address:
                    st.error("Please complete all required fields.")

                else:
                    st.success(
                        "Your order details have been entered successfully."
                    )

                    st.info(
                        "This is a demonstration. Your order has not been "
                        "sent to a delivery company or saved to a server."
                    )


elif menu == "About":

    st.title("About SALAH STORE")

    st.write(
        "SALAH STORE is an online fashion store concept "
        "created to make shopping simple and enjoyable."
    )

    st.subheader("Why choose us?")

    st.write("Modern clothing collection")
    st.write("Simple shopping experience")
    st.write("Easy product selection")
    st.write("Cash on delivery demonstration")


st.markdown("""
<div class="footer">
    <h3>SALAH STORE</h3>
    <p>Thank you for visiting our store.</p>
</div>
""", unsafe_allow_html=True)
