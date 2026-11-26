
import streamlit as st
import time

# Настройки на страницата
st.set_page_config(
    page_title="Моята библиотека",
    page_icon="📚",
    layout="wide"
)

# Дизайн и анимации
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #141e30, #243b55);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.book-card {
    background: linear-gradient(135deg, #667eea, #764ba2);
    padding: 20px;
    border-radius: 18px;
    margin: 10px 0;
    color: white;
    box-shadow: 0 5px 15px #0005;
    transition: 0.3s;
    animation: appear 0.7s ease;
}

.book-card:hover {
    transform: scale(1.04);
    box-shadow: 0 10px 25px #0008;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.stButton button {
    border-radius: 12px;
    background: linear-gradient(90deg, #8e44ad, #3498db);
    color: white;
    border: none;
    transition: 0.3s;
}

.stButton button:hover {
    transform: scale(1.05);
    color: white;
}
</style>
""", unsafe_allow_html=True)


# Запазване на книгите
if "books" not in st.session_state:
    st.session_state.books = [
        "Хари Потър",
        "Малкият принц",
        "Хобит",
        "1984",
        "Под игото"
    ]

# Заглавие
st.title("📚 Моята дигитална библиотека")
st.markdown("### ✨ Добре дошли в света на книгите!")
st.divider()

# Статистика
col1, col2 = st.columns(2)

with col1:
    st.metric("📚 Общо книги", len(st.session_state.books))

with col2:
    st.metric("⭐ Любимо занимание", "Четене")

st.divider()

# Добавяне на книга
st.subheader("➕ Добавяне на нова книга")

new_book = st.text_input(
    "Въведете заглавие:",
    placeholder="Например: Властелинът на пръстените"
)

if st.button("Добави книга"):
    if new_book.strip() == "":
        st.warning("Моля, въведете заглавие!")

    elif new_book.strip() in st.session_state.books:
        st.warning("Тази книга вече съществува!")

    else:
        st.session_state.books.append(new_book.strip())
        st.success("Книгата е добавена успешно! 🎉")
        st.balloons()
        st.rerun()

st.divider()

# Търсене
st.subheader("🔍 Търсене на книга")

search = st.text_input(
    "Каква книга търсите?",
    placeholder="Напишете заглавие..."
)

if search:
    results = [
        book for book in st.session_state.books
        if search.lower() in book.lower()
    ]

    if results:
        for book in results:
            st.success("📖 Намерена книга: " + book)
    else:
        st.warning("Не е намерена такава книга!")

st.divider()

# Всички книги
st.subheader("📖 Всички книги")

if st.session_state.books:
    for i, book in enumerate(st.session_state.books):
        st.markdown(
            f"""
            <div class="book-card">
                <h3>📕 {book}</h3>
                <p>Книга № {i + 1}</p>
            </div>
            """,
            unsafe_allow_html=True
        )
else:
    st.info("Библиотеката е празна!")

st.divider()

# Сортиране
st.subheader("🔤 Сортиране")

if st.button("Сортирай по азбучен ред"):
    st.session_state.books.sort(key=str.lower)
    st.success("Книгите са сортирани!")
    st.rerun()

# Изтриване
st.subheader("🗑️ Изтриване на книга")

if st.session_state.books:
    selected_book = st.selectbox(
        "Изберете книга:",
        st.session_state.books
    )

    if st.button("Изтрий избраната книга"):
        st.session_state.books.remove(selected_book)
        st.success("Книгата е изтрита!")
        st.toast("Книгата беше премахната! 🗑️")
        st.rerun()
else:
    st.info("Няма книги за изтриване.")

st.divider()

# Галерия
st.subheader("🌟 Препоръчани книги")

col1, col2, col3 = st.columns(3)

with col1:
    st.image(
        "https://covers.openlibrary.org/b/isbn/9780747532699-M.jpg"
    )
    st.write("📘 Хари Потър")

with col2:
    st.image(
        "https://covers.openlibrary.org/b/isbn/9780156012195-M.jpg"
    )
    st.write("📗 Малкият принц")

with col3:
    st.image(
        "https://covers.openlibrary.org/b/isbn/9780547928227-M.jpg"
    )
    st.write("📙 Хобит")

st.divider()

# Финална анимация
st.markdown(
    "<h2 style='text-align:center;'>"
    "✨ Всяка книга е ново приключение! ✨"
    "</h2>",
    unsafe_allow_html=True
)

if st.button("🎉 Изненадай ме!"):
    st.balloons()
    st.snow()
    st.success("Продължавай да четеш и откриваш нови светове!")
