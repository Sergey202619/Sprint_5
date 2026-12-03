INPUT_NAME = "//div[label[contains(text(),'Имя')]]//input" # Поле "Имя" в форме регистрации
INPUT_LOGIN = "//div[label[contains(text(),'Email')]]//input" # Поле "Email" в форме регистрации
INPUT_PASSWORD = "//div[label[contains(text(),'Пароль')]]//input" # Поле "Пароль" в форме регистрации
BUTTON_REGISTRATION = '//button[normalize-space()="Зарегистрироваться"]' # Кнопка "Зарегестрироваться" в форме регистрации
INCORRECT_PASSWORD = "//p[normalize-space()='Некорректный пароль']" # Надпись "Некорректный пароль" в форме регистрации
BUTTON_LOGIN_ACCOUNT = '//button[normalize-space()="Войти в аккаунт"]' # Кнопка "Войти в аккаунт" на главной странице
FIELD_IMAIL = "//div[label[contains(text(),'Email')]]//input" # Поле "Email" в форме авторизации
ENTRY_TITLE = "//h2[normalize-space()='Вход']" # Надпись "Вход" на странице авторизации
FIELD_PASSWORD = "//div[label[contains(text(),'Пароль')]]//input" # Поле "Пароль" в форме авторизации
BUTTON_ENTRY = '//button[normalize-space()="Войти"]' # Кнопка "Войти" в форме авторизации
BUTTON_ORDER = '//button[normalize-space()="Оформить заказ"]' # Кнопка "Оформть заказ" на главной странице авторизованного пользователя
BUTTON_PERSONAL_CABINET = "//a[.//p[normalize-space()='Личный Кабинет']]" # Кнопка "Личный кабинет" на главной странице
LINK_ENTER = "//a[normalize-space()='Войти']" # Кнопка "Войти" в форме регистрации и в форме востановления пароля
LINK_TO_REGISTR = "//a[normalize-space()='Зарегистрироваться']" # Кнопка "Зарегистрироваться" в форме входа в личный кабинет
LINK_RESTORE_THE_PASSWORD = "//a[normalize-space()='Восстановить пароль']" # Кнопка "Восстановить пароль" в форме входа в личный кабинет
LINK_ACCOUNT = "//a[normalize-space()='Профиль']" # Тэг "Профиль" в форме личный кабинет
BUTTON_CONSTRUKTOR = "//a[.//p[normalize-space()='Конструктор']]" # Кнопка "Конструктор" в форме личный кабинет
LINK_LOGO = "//a[@href='/']" # Логотип "stellars burgers" в форме личный кабинет
BUTTON_EXIT = '//button[normalize-space()="Выход"]' # Кнопка "Выход" в форме личный кабинет
TAB_BUNS = "//div[contains(@class, 'tab_tab') and contains(normalize-space(), 'Булки')]" # Таб "Булки" в форме конструктор
TAB_SAUCES = "//div[contains(@class, 'tab_tab') and contains(normalize-space(), 'Соусы')]" # Таб "Соусы" в форме конструктор
TAB_FILLINGS = "//div[contains(@class, 'tab_tab') and contains(normalize-space(), 'Начинки')]" # Таб "Начинки" в форме конструктор
ACTIVE_TAB_SAUCES = "//div[contains(@class, 'tab_tab_type_current') and contains(normalize-space(), 'Соусы')]" # Активный таб "Соусы" в форме конструктор
ACTIVE_TAB_BUNS = "//div[contains(@class, 'tab_tab_type_current') and contains(normalize-space(), 'Булки')]" # Активный таб "Булки" в форме конструктор
ACTIVE_TAB_FILLINGS = "//div[contains(@class, 'tab_tab_type_current') and contains(normalize-space(), 'Начинки')]" # Активный таб "Начинки" в форме конструктор