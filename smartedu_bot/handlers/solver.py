from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states import SolverState
from data.books import BOOKS
from keyboards import subjects_keyboard, authors_keyboard

router = Router()

@router.message(lambda m: m.text == "Решалка")
async def solver_start(message: Message, state: FSMContext):
    await message.answer("В каком ты классе?")
    await state.set_state(SolverState.choose_class)


@router.message(SolverState.choose_class)
async def solver_class(message: Message, state: FSMContext):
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
    await state.set_state(SolverState.choose_subject)


@router.message(SolverState.choose_subject)
async def solver_subject(message: Message, state: FSMContext):
    subject = message.text.strip()
    data = await state.get_data()
    user_class = data["class_"]

    authors = []
    for key in BOOKS:
        if user_class in key and subject in BOOKS[key]:
            authors = BOOKS[key][subject]

    if not authors:
        await message.answer("Учебник не найден.")
        return

    await state.update_data(subject=subject)

    await message.answer(
        "Выбери учебник:",
        reply_markup=authors_keyboard(authors)
    )
    await state.set_state(SolverState.choose_task)


@router.message(SolverState.choose_task)
async def solver_book_selected(message: Message, state: FSMContext):
    author = message.text.strip()
    data = await state.get_data()

    await state.update_data(author=author)

    await message.answer(
        f"Выбран учебник:\n"
        f"Класс: {data['class_']}\n"
        f"Предмет: {data['subject']}\n"
        f"Автор: {author}\n\n"
        f"Введите номер задания (например: №395)."
    )

from services.pdf import get_page_text
from data.books import BOOKS

@router.message(SolverState.choose_task)
async def solver_task(message: Message, state: FSMContext):
    task = message.text.strip()
    data = await state.get_data()

    user_class = data["class_"]
    subject = data["subject"]
    author = data["author"]

    pdf_path = None
    for key in BOOKS:
        if user_class in key:
            pdf_path = BOOKS[key][subject][author]

    if not pdf_path:
        await message.answer("PDF учебника не найден.")
        return

    # ВРЕМЕННО: считаем, что номер задания = номер страницы
    page_number = int("".join(filter(str.isdigit, task)))

    text = get_page_text(pdf_path, page_number)

    await message.answer(
        "Найден фрагмент учебника:\n\n"
        f"{text[:3500]}\n\n"
        "⚠️ Ответ будет сгенерирован нейросетью."
    )

from services.ai import solve_task

@router.message(SolverState.choose_task)
async def solver_task(message: Message, state: FSMContext):
    task = message.text.strip()
    data = await state.get_data()

    user_class = data["class_"]
    subject = data["subject"]
    author = data["author"]

    pdf_path = None
    for key in BOOKS:
        if user_class in key:
            pdf_path = BOOKS[key][subject][author]

    if not pdf_path:
        await message.answer("Учебник не найден.")
        return

    page_number = int("".join(filter(str.isdigit, task)))
    text = get_page_text(pdf_path, page_number)

    await message.answer("Готовлю решение, подожди...")

    solution = solve_task(text, task)

    await message.answer(
        f"{solution}\n\n"
        "⚠️ Ответ сгенерирован нейросетью."
    )

    await state.clear()
