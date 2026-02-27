# FlashRoute
Bu telegram-bot hamda web ilova bo'lib, u havolalarni qisqartirib
beradi, hamda shu qisqartirilgan havola necha marta click qilinganini
hisoblaydi. Ya'ni eski havola o'rniga bu ilova generatsiya qilgan qisqa 
havoladan foydalaniladi. Bunda kesh uchun redisdan hamda havolalarni
qisqartirishda base62'dan foydalandim. Qisqartirilgan havolalar va ularning
clicklari soni cache'da saqlanadi. Har 5 daqiqada cache'dagi ma'lumotlar 
asosiy database'ga nusxalanadi.
