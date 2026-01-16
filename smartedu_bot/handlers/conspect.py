from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states import ConspectState
from data.books import BOOKS
from keyboards import subjects_keyboard, authors_keyboard
from services.pdf import get_page_text
from services.ai import make_conspect

router = Router()

@router.message(lambda m: m.text == "Конспект")
async def conspect_start(message: Message, state: FSMContext):
    await message.answer("В каком ты классе?")
    await state.set_state(ConspectState.choose_class)


@router.message(ConspectState.choose_class)
async def conspect_class(message: Message, state: FSMContext):
    user_class = message.text.strip()
    await state.update_data(class_=user_class)

    subjects = set()
    for key in BOOKS:
        if user_class in key:
            subjects.update(BOOKS[key].keys())

    if not subjects:
        await message.answer("Для этого класса пока нет учебников.")
        return

    await message.answer(
        "Выбери предмет:",
        reply_markup=subjects_keyboard(list(subjects))
    )
    await state.set_state(ConspectState.choose_subject)


@router.message(ConspectState.choose_subject)
async def conspect_subject(message: Message, state: FSMContext):
    subject = message.text.strip()
    data = await state.get_data()
    user_class = data["class_"]

    authors = []
    for key in BOOKS:
        if user_class in key and subject in BOOKS[key]:
            authors = BOOKS[key][subject]

    await state.update_data(subject=subject)

    await message.answer(
        "Выбери учебник:",
        reply_markup=authors_keyboard(authors)
    )
    await state.set_state(ConspectState.choose_paragraph)


@router.message(ConspectState.choose_paragraph)
async def conspect_paragraph(message: Message, state: FSMContext):
    topic = message.text.strip()
    data = await state.get_data()

    user_class = data["class_"]
    subject = data["subject"]
    author = topic  # временно используем ввод как ключ

    pdf_path = None
    for key in BOOKS:
        if user_class in key:
            pdf_path = list(BOOKS[key][subject].values())[0]

    if not pdf_path:
        await message.answer("Учебник не найден.")
        return

    page_number = int("".join(filter(str.isdigit, topic)))
    text = get_page_text(pdf_path, page_number)

    await message.answer("Готовлю конспект, подожди...")

    conspect = make_conspect(text, topic)

    await message.answer(
        f"{conspect}\n\n"
        "⚠️ Ответ сгенерирован нейросетью."
    )

    await state.clear()
