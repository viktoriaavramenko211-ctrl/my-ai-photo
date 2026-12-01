```python
import streamlit as st
import requests
from urllib.parse import quote

st.set_page_config(page_title="Мой ИИ-фото", page_icon="🎨")
st.title("🎨 Мой ИИ-генератор фото")
st.write("Напиши промпт по-английски — получишь картинку. Бесплатно, до 20 в день.")

prompt = st.text_input("Промпт (по-английски):", placeholder="a fluffy orange cat on a wooden table, soft light, photorealistic")

if st.button("Нарисовать"):
    if not prompt.strip():
        st.warning("Сначала напиши промпт.")
    else:
        with st.spinner("Рисую... 10–30 секунд"):
            safe = quote(prompt)
            url = f"https://image.pollinations.ai/prompt/{safe}?width=768&height=768&nologo=true"
            try:
                r = requests.get(url, timeout=120)
                if r.status_code == 200 and r.headers.get("content-type", "").startswith("image"):
                    st.image(r.content, caption=prompt)
                    st.download_button("💾 Скачать картинку", r.content, file_name="ai_photo.jpg", mime="image/jpeg")
                else:
                    st.error(f"Не получилось (код {r.status_code}). Попробуй ещё раз или измени промпт.")
            except Exception as e:
                st.error("Ошибка соединения. Проверь интернет и попробуй снова.")
                st.caption(str(e))
```
