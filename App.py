
import streamlit as st
import requests

st.set_page_config(
    page_title="Salah Store",
    page_icon="🛍️",
    layout="wide"
)

# -----------------------------
# تصميم المتجر
# -----------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Cairo', sans-serif;
}

.stApp {
    background: #f7f7f7;
}

header {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(120deg, #111827, #374151);
    color: white;
    padding: 45px 25px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
}

.hero p {
    font-size: 18px;
    color: #e5e7eb;
}

.product-card {
    background: white;
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 15px;
    border: 1px solid #eeeeee;
}

.price {
    font-size: 22px;
    font-weight: bold;
    color: #111827;
}

.stButton button {
    background: #111827;
    color: white;
    border-radius: 10px;
    border: none;
    min-height: 42px;
    font-weight: bold;
}

.stButton button:hover {
    background: #374151;
    color: white;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #777;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# المنتجات والأسعار
# -----------------------------

products = [
    {
        "name": "قميص أبيض كلاسيكي",
        "price": 2500,
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=800",
        "description": "قميص بتصميم بسيط وأنيق."
    },
    {
        "name": "سترة سوداء",
        "price": 5500,
        "image": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=800",
        "description": "سترة عصرية للاستخدام اليومي."
    },
    {
        "name": "قميص رياضي",
        "price": 3500,
        "image": "https://images.unsplash.com/photo-1523398002811-999ca8dec234?w=800",
        "description": "تصميم رياضي مريح."
    },
    {
        "name": "حذاء رياضي",
        "price": 6500,
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800",
        "description": "حذاء رياضي بتصميم عصري."
    }
]

if "cart" not in st.session_state:
    st.session_state.cart = {}

# -----------------------------
# رأس المتجر
# -----------------------------

st.markdown("""
<div class="hero">
    <h1>SALAH STORE</h1>
    <p>اكتشف أسلوبك. اختر أناقتك.</p>
    <p>أحدث الملابس بتصاميم عصرية</p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# شريط التنقل
# -----------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.write("🏠 الرئيسية")

with col2:
    st.write("👕 المنتجات")

with col3:
    st.write("🛒 سلة المشتريات")

st.divider()

# -----------------------------
# عرض المنتجات
# -----------------------------

st.header("✨ أحدث المنتجات")
st.write("اختر المنتج الذي يعجبك وأضفه إلى سلة المشتريات.")

columns = st.columns(2)

for index, product in enumerate(products):

    with columns[index % 2]:

        st.markdown('<div class="product-card">', unsafe_allow_html=True)

        st.image(
            product["image"],
            use_container_width=True
        )

        st.subheader(product["name"])
        st.write(product["description"])

        st.markdown(
            f'<p class="price">{product["price"]:,} دج</p>',
            unsafe_allow_html=True
        )

        size = st.selectbox(
            "المقاس",
            ["S", "M", "L", "XL", "XXL"],
            key=f"size_{index}"
        )

        if st.button(
            "🛒 أضف إلى السلة",
            key=f"add_{index}",
            use_container_width=True
        ):

            cart_key = f"{product['name']}|{size}"

            if cart_key in st.session_state.cart:
                st.session_state.cart[cart_key]["quantity"] += 1
            else:
                st.session_state.cart[cart_key] = {
                    "name": product["name"],
                    "price": product["price"],
                    "size": size,
                    "quantity": 1
                }

            st.success("تمت إضافة المنتج إلى السلة!")

        st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# سلة المشتريات
# -----------------------------

st.divider()
st.header("🛒 سلة المشتريات")

total = 0

if st.session_state.cart:

    for key, item in list(st.session_state.cart.items()):

        col1, col2, col3 = st.columns([3, 1, 1])

        with col1:
            st.write(
                f"**{item['name']}** — المقاس {item['size']}"
            )

        with col2:
            st.write(f"الكمية: {item['quantity']}")

        with col3:
            if st.button("حذف", key=f"remove_{key}"):
                del st.session_state.cart[key]
                st.rerun()

        subtotal = item["price"] * item["quantity"]
        total += subtotal

        st.caption(f"المجموع: {subtotal:,} دج")

    st.markdown(f"### الإجمالي: {total:,} دج")

    if st.button("إفراغ السلة"):
        st.session_state.cart = {}
        st.rerun()

else:
    st.info("سلة المشتريات فارغة. أضف بعض المنتجات أولاً.")

# -----------------------------
# إتمام الطلب
# -----------------------------

st.divider()
st.header("📦 إتمام الطلب")

if st.session_state.cart:

    with st.form("checkout"):

        customer_name = st.text_input("الاسم الكامل")

        phone = st.text_input("رقم الهاتف")

        wilaya = st.selectbox(
            "الولاية",
            [
                "الجزائر", "وهران", "قسنطينة", "البليدة",
                "تيزي وزو", "سطيف", "باتنة", "بجاية",
                "بومرداس", "تيبازة", "ولاية أخرى"
            ]
        )

        address = st.text_area("العنوان بالتفصيل")

        courier = st.selectbox(
            "شركة التوصيل",
            ["Yalidine", "ZR Express", "Maystro Delivery"]
        )

        payment = st.selectbox(
            "طريقة الدفع",
            ["الدفع عند الاستلام"]
        )

        confirm = st.form_submit_button(
            "تأكيد الطلب",
            use_container_width=True
        )

    if confirm:

        if not customer_name or not phone or not address:
            st.error("يرجى ملء جميع المعلومات.")

        elif not phone.isdigit() or len(phone) != 10:
            st.error("رقم الهاتف يجب أن يتكون من 10 أرقام.")

        else:

            order_message = f"""
طلب جديد من SALAH STORE

الاسم: {customer_name}
الهاتف: {phone}
الولاية: {wilaya}
العنوان: {address}

المنتجات:
"""

            for item in st.session_state.cart.values():
                order_message += (
                    f"\n{item['name']}"
                    f" | المقاس: {item['size']}"
                    f" | الكمية: {item['quantity']}"
                    f" | السعر: {item['price'] * item['quantity']} دج"
                )

            order_message += f"""

الإجمالي: {total} دج
شركة التوصيل: {courier}
الدفع: {payment}

الحالة: بانتظار تأكيد البائع.
"""

            try:
                token = st.secrets.get("TELEGRAM_BOT_TOKEN", "")
                chat_id = st.secrets.get("TELEGRAM_CHAT_ID", "")
            except Exception:
                token = ""
                chat_id = ""

            if token and chat_id:

                try:
                    response = requests.post(
                        f"https://api.telegram.org/bot{token}/sendMessage",
                        data={
                            "chat_id": chat_id,
                            "text": order_message
                        },
                        timeout=15
                    )

                    if response.ok:
                        st.success("تم إرسال طلبك بنجاح!")
                        st.session_state.cart = {}
                    else:
                        st.error("تعذر إرسال الطلب. حاول لاحقاً.")

                except requests.RequestException:
                    st.error("حدث خطأ في الاتصال.")

            else:
                st.warning(
                    "الطلب جاهز، لكن استقبال الطلبات غير مفعّل. "
                    "يجب إعداد Telegram أولاً."
                )

else:
    st.info("أضف منتجاً إلى السلة حتى تتمكن من إتمام الطلب.")

# -----------------------------
# نهاية المتجر
# -----------------------------

st.divider()

st.markdown("""
<div class="footer">
    <h3>SALAH STORE</h3>
    <p>شكراً لزيارتكم متجرنا</p>
    <p>© 2026 Salah Store</p>
</div>
""", unsafe_allow_html=True)
```

## 2. أنشئ ملفاً ثانياً

في GitHub أنشئ ملفاً جديداً باسم:

`requirements.txt`

واكتب داخله:

```text
streamlit
requests
```

## 3. احفظ الملفات

اضغط `Commit changes` لكل ملف حتى يتم حفظه في المستودع.

## 4. تجهيز استقبال الطلبات

عند إعداد Telegram، سنضيف بيانات البوت في إعدادات أسرار Streamlit Cloud، وليس داخل GitHub. لا تنشر رمز البوت أو بيانات الزبائن علناً.

## 5. نشر المتجر والحصول على الرابط

<AsyncImage query="Streamlit Community Cloud deploy app GitHub repository deployment interface screenshot" aspectRatio="16:9" width="100%" />

سنستخدم <Link url="https://share.streamlit.io/" title="Streamlit Community Cloud"/>:

1. ادخل بحساب GitHub.
2. اختر المستودع `Salah_store`.
3. اختر الملف `app.py`.
4. اضغط Deploy.

بعد نجاح النشر ستحصل على رابط شبيه بـ `https://salah-store.streamlit.app`، ويمكنك إرساله في واتساب.

**تنبيه مهم:** قبل استقبال طلبات حقيقية، اجعل ولي أمرك يساعدك في إدارة بيانات الزبائن والحسابات التجارية. والكود الحالي نموذج متجر قابل للتطوير؛ لا يحفظ الطلبات في قاعدة بيانات ولا ينشئ شحنات تلقائياً.

**الخطوة التالية:** احفظ `app.py` و`requirements.txt` أولاً، ثم أخبرني «تم» لنكمل النشر خطوة بخطوة.
