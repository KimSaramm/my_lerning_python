name_users = ['Alex', 'Eva', 'Rob', 'Admin', 'Bob']
name_users_new = ['Alex', 'Ken', 'Dima', 'Admin', 'Alan']

for name_users_news in name_users_new:
	if name_users_news in name_users:
		print(f"Пользователь с именем {name_users_news} уже зарегистрирован")
	else:
		print(f"Имя {name_users_news} доступно для выбора")



