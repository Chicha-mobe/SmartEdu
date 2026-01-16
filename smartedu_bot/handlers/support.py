from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states import SupportState
from config import ADMIN_ID

router = Router()

@router.message(lambda m: m.text == "Написать в поддержку")
async def support_start(message: Message, state: FSMContext):
    await message.answer("Напишите ваш вопрос.")
    await state.set_state(SupportState.waiting_message)
