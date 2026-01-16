from aiogram.fsm.state import State, StatesGroup

class SolverState(StatesGroup):
    choose_class = State()
    choose_subject = State()
    choose_task = State()

class ConspectState(StatesGroup):
    choose_class = State()
    choose_subject = State()
    choose_paragraph = State()

class SupportState(StatesGroup):
    waiting_message = State()

class AdminAddBook(StatesGroup):
    waiting_class = State()
    waiting_subject = State()
    waiting_author = State()
    waiting_pdf = State()
