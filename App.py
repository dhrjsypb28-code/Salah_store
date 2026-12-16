
import streamlit as st
from supabase import create_client
import json

st.set_page_config(
    page_title="SALAH STORE",
    page_icon="🛍️",
    layout="wide"
)

# التصميم
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700;800&display=swap');
html, body, [class*="css"] {
    font-family: Cairo, sans-serif;
}
.stApp {
    background: #f5f6fa;
}
.hero {
    background: linear-gradient(120deg,#111827,#334e7d);
    color: white;
    padding: 35px;
    border-radius: 20px;
    text-align: center;
}
.price {
    color: #087f5b;
    font-size: 22px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# الاتصال بقاعدة البيانات
def database():
    try:
        return create_client(
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_KEY"]
        )
    except Exception:
        return None

# المنتجات
products = [
    {
        "id": "M001",
        "name": "قميص كلاسيكي",
        "category": "رجال",
        "price": 3200,
        "image": "https://images.unsplash.com/photo-1596755389378-c31d21fd1273?w=800",
        "sizes": ["S", "M", "L", "XL"],
        "colors": ["أسود", "أبيض", "أزرق"]
    },
    {
        "id": "W001",
        "name": "فستان أنيق",
        "category": "نساء",
        "price": 4900,
        "image": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=800",
        "sizes": ["S", "M", "L"],
        "colors": ["أسود", "أحمر"]
    },
    {
        "id": "S001",
        "name": "حذاء رياضي",
        "category": "أحذية",
        "price": 6200,
        "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800",
        "sizes": ["38", "39", "40", "41", "42"],
        "colors": ["أبيض", "أسود"]
    },
    {
        "id": "M002",
        "name": "تيشيرت",
        "category": "رجال",
        "price": 1900,
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=800",
        "sizes": ["S", "M", "L", "XL"],
        "colors": ["أبيض", "أسود"]
    }
]

if "cart" not in st.session_state:
    st.session_state.cart = []

if "admin" not in st.session_state:
    st.session_state.admin = False

# القائمة
page = st.sidebar.radio(
    "القائمة",
    ["الرئيسية", "سلة المشتريات", "لوحة الإدارة"]
)

st.markdown("""
<div class="hero" dir="rtl">
<h1>🛍️ SALAH STORE</h1>
<p>أناقتك تبدأ من هنا</p>
<p>أفضل الملابس بأسعار مناسبة</p>
</div>
""", unsafe_allow_html=True)

# الصفحة الرئيسية
if page == "الرئيسية":

    st.title("✨ منتجاتنا")

    category = st.selectbox(
        "اختر القسم",
        ["الكل", "رجال", "نساء", "أحذية"]
    )

    search = st.text_input("ابحث عن منتج")

    shown = products

    if category != "الكل":
        shown = [
            p for p in shown
            if p["category"] == category
        ]

    if search:
        shown = [
            p for p in shown
            if search.lower() in p["name"].lower()
        ]

    cols = st.columns(2)

    for i, p in enumerate(shown):

        with cols[i % 2]:

            st.image(p["image"], use_container_width=True)

            st.subheader(p["name"])

            st.markdown(
                f'<p class="price">{p["price"]} دج</p>',
                unsafe_allow_html=True
            )

            size = st.selectbox(
                "المقاس",
                p["sizes"],
                key=f"size_{p['id']}"
            )

            color = st.selectbox(
                "اللون",
                p["colors"],
                key=f"color_{p['id']}"
            )

            quantity = st.number_input(
                "الكمية",
                min_value=1,
                max_value=10,
                value=1,
                key=f"qty_{p['id']}"
            )

            if st.button(
                "أضف إلى السلة",
                key=f"add_{p['id']}",
                use_container_width=True
            ):

                st.session_state.cart.append({
                    "id": p["id"],
                    "name": p["name"],
                    "price": p["price"],
                    "size": size,
                    "color": color,
                    "quantity": quantity
                })

                st.success("تمت الإضافة إلى السلة!")

# سلة المشتريات
elif page == "سلة المشتريات":

    st.title("🛒 سلة المشتريات")

    cart = st.session_state.cart

    if not cart:
        st.info("السلة فارغة")

    else:

        total = 0

        for item in cart:

            line = item["price"] * item["quantity"]
            total += line

            st.write(
                f'{item["name"]} | {item["size"]} | '
                f'{item["color"]} | {item["quantity"]} قطعة'
            )

            st.write(f"{line} دج")

        st.markdown(f"## المجموع: {total} دج")

        st.divider()

        st.subheader("📦 معلومات التوصيل")

        with st.form("order_form"):

            name = st.text_input("الاسم الكامل")

            phone = st.text_input("رقم الهاتف")

            wilaya = st.selectbox(
                "الولاية",
                [
                    "الجزائر",
                    "البليدة",
                    "وهران",
                    "تيزي وزو",
                    "بجاية",
                    "سطيف",
                    "قسنطينة",
                    "باتنة",
                    "الشلف",
                    "المدية",
                    "بومرداس",
                    "تيبازة"
                ]
            )

            address = st.text_area("العنوان بالتفصيل")

            delivery = st.selectbox(
                "شركة التوصيل المفضلة",
                ["Yalidine", "ZR Express", "Maystro", "لا تفضيل"]
            )

            submit = st.form_submit_button(
                "تأكيد الطلب",
                use_container_width=True
            )

        if submit:

            if not name.strip() or not phone.strip() or not address.strip():
                st.error("يرجى ملء جميع المعلومات")

            else:

                client = database()

                if client is None:
                    st.error("تعذر الاتصال بقاعدة البيانات")

                else:

                    order = {
                        "customer_nam": name.strip(),
                        "phone": phone.strip(),
                        "wilaya": wilaya,
                        "address": address.strip(),
                        "items": cart,
                        "total": total,
                        "status": "جديد"
                    }

                    try:

                        result = client.table(
                            "orders"
                        ).insert(order).execute()

                        st.success("تم إرسال طلبك بنجاح!")

                        st.info(
                            "سنتصل بك لتأكيد الطلب."
                        )

                        st.session_state.cart = []

                    except Exception:
                        st.error(
                            "حدث خطأ أثناء حفظ الطلب. "
                            "تحقق من قاعدة البيانات."
                        )

# لوحة الإدارة
elif page == "لوحة الإدارة":

    st.title("🔐 لوحة الإدارة")

    if not st.session_state.admin:

        password = st.text_input(
            "كلمة مرور الإدارة",
            type="password"
        )

        if st.button("دخول"):

            try:
                if password == st.secrets["ADMIN_PASSWORD"]:
                    st.session_state.admin = True
                    st.rerun()
                else:
                    st.error("كلمة المرور خاطئة")

            except Exception:
                st.error("إعداد ADMIN_PASSWORD غير موجود")

    else:

        if st.button("تسجيل الخروج"):
            st.session_state.admin = False
            st.rerun()

        client = database()

        if client:

            try:

                result = (
                    client.table("orders")
                    .select("*")
                    .order("created_at", desc=True)
                    .execute()
                )

                orders = result.data or []

                st.metric("عدد الطلبات", len(orders))

                st.divider()

                for order in orders:

                    with st.expander(
                        f'طلب #{order["id"]} - {order["customer_nam"]}'
                    ):

                        st.write("الاسم:", order["customer_nam"])
                        st.write("الهاتف:", order["phone"])
                        st.write("الولاية:", order["wilaya"])
                        st.write("العنوان:", order["address"])
                        st.write("المبلغ:", order["total"], "دج")

                        st.write("المنتجات:")

                        items = order["items"]

                        if isinstance(items, str):
                            items = json.loads(items)

                        for item in items:
                            st.write(
                                f'- {item["name"]} | '
                                f'{item["size"]} | '
                                f'{item["color"]} | '
                                f'الكمية: {item["quantity"]}'
                            )

                        statuses = [
                            "جديد",
                            "تم التأكيد",
                            "قيد التحضير",
                            "تم الشحن",
                            "تم التسليم",
                            "ملغى"
                        ]

                        current = order.get("status", "جديد")

                        new_status = st.selectbox(
                            "حالة الطلب",
                            statuses,
                            index=(
                                statuses.index(current)
                                if current in statuses else 0
                            ),
                            key=f'status_{order["id"]}'
                        )

                        if st.button(
                            "حفظ الحالة",
                            key=f'save_{order["id"]}'
                        ):

                            client.table("orders").update(
                                {"status": new_status}
                            ).eq("id", order["id"]).execute()

                            st.success("تم تحديث الطلب")
                            st.rerun()

            except Exception:
                st.error("تعذر جلب الطلبات من قاعدة البيانات")

        else:
            st.error("تحقق من إعدادات Supabase")

st.divider()

st.caption(
    "SALAH STORE © 2026 | الدفع عند الاستلام"
)
