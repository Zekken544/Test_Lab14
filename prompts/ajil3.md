# Ажил 3 — Локаторын засвар

AI: ChatGPT (Codex)
Огноо: 2026-12-17

## Өгсөн мэдээлэл

demo-v2.html-ийн бүтэн DOM болон tests_pw/login.spec.ts-ийг өгсөн.
Хуучин `#loginBtn` локатор v2 дээр TimeoutError үүсгэсэн.

## AI-ийн санал

Шинэ локатор: `form.auth-form button[type="submit"]`

DOM-д auth-form дотор нэг submit товч байсан тул тухайн хуудсанд
итгэлцэл өндөр гэж үзсэн. CSS class өөрчлөгдвөл локатор дахин эвдэрч болно.

Семантик хувилбар:
`page.getByRole('button', { name: 'Нэвтрэх', exact: true })`

AI хоёр тусдаа тестийн код өгсөн. Оюутан ажиллуулж үр дүнг шалгасан.
Код нь tests_pw/login.spec.ts-д хадгалагдсан.
