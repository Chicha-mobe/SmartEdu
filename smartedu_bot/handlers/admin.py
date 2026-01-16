from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from config import ADMIN_ID
from states import AdminAddBook
from services.books_storage import add_book
from pathlib import Path

router = Router()

@router.message(lambda m: m.from_user.id == ADMIN_ID and m.text == "/add_book")
async def add_book_start(message: Message, state: FSMContext):
    await message.answer("Введите класс (например: 11 или 10-11):")
    await state.set_state(AdminAddBook.waiting_class)


@router.message(AdminAddBook.waiting_class)
async def add_book_class(message: Message, state: FSMContext):
    await state.update_data(class_=message.text.strip())
    await message.answer("Введите предмет:")
    await state.set_state(AdminAddBook.waiting_subject)


@router.message(AdminAddBook.waiting_subject)
async def add_book_subject(message: Message, state: FSMContext):
    await state.update_data(subject=message.text.strip())
    await message.answer("Введите автора учебника:")
    await state.set_state(AdminAddBook.waiting_author)


@router.message(AdminAddBook.waiting_author)
async def add_book_author(message: Message, state: FSMContext):
    await state.update_data(author=message.text.strip())
    await message.answer("Теперь отправьте PDF файл учебника:")
    await state.set_state(AdminAddBook.waiting_pdf)


@router.message(AdminAddBook.waiting_pdf)
async def add_book_pdf(message: Message, state: FSMContext):
    if not message.document:
        await message.answer("Нужно отправить PDF файл.")
        return

    data = await state.get_data()

    file = message.document
    file_path = Path("data/books") / file.file_name
    file_path.parent.mkdir(parents=True, exist_ok=True)

    await message.bot.download(file, destination=file_path)

    add_book(
        class_=data["class_"],
        subject=data["subject"],
        author=data["author"],
        pdf_path=str(file_path)
    )

    await message.answer("Учебник успешно добавлен.")
    await state.clear()
