"""Mô tả từng tuyến cho trang /tuyen/<slug> (vi, en, ru). Sửa xong chạy python3 scripts/build.py."""

ROUTE_TEXT = {
    "hcm-mn": {
        "intro": (
            "Từ Sài Gòn ra Mũi Né giờ đi cao tốc Dầu Giây – Phan Thiết nên êm và nhanh hơn trước nhiều. Hai bên là vườn cây trái Đồng Nai rồi đến thanh long Bình Thuận, cuối đường là biển và những đồi cát. Tuyến này hợp với gia đình đi nghỉ biển cuối tuần, khách nước ngoài và nhóm bạn mang theo đồ lướt ván diều.",
            "The Dau Giay – Phan Thiet expressway has made the drive from Saigon to Mui Ne smooth and quick. You pass Dong Nai orchards and Binh Thuan dragon fruit farms before the sea and sand dunes appear. It suits families heading for a beach weekend, international travellers and kitesurfers with gear, picked up at your door and dropped right at the resort.",
            "Скоростная трасса Даузай – Фантхьет сделала дорогу из Хошимина в Муйне ровной и быстрой. По пути фруктовые сады провинции Донгнай, затем плантации питахайи Биньтхуана, а в конце море и песчаные дюны. Маршрут удобен семьям на пляжный отдых, иностранным туристам и кайтсёрферам со снаряжением: заберём от двери и довезём прямо до отеля.",
        ),
        "stops": [
            ("Long Khánh: vựa trái cây, ghé mua chôm chôm, sầu riêng", "Long Khanh: fruit country, buy rambutan or durian in season", "Лонгкхань: фруктовый край, сезонные рамбутаны и дуриан"),
            ("Tháp Chàm Poshanư: tháp cổ trên đồi giữa Phan Thiết và Mũi Né", "Po Sah Inu: old Cham towers on a hill near Mui Ne", "Башни По Шану: древние чамские башни на холме у Муйне"),
            ("Suối Tiên và đồi cát đỏ: đặc sản cảnh quan Mũi Né", "Fairy Stream and red dunes: Mui Ne's signature sights", "Ручей Фей и Красные дюны: визитная карточка Муйне"),
        ],
        "tip": (
            "Nên xuất phát trước 7 giờ sáng hoặc sau 9 giờ để tránh kẹt xe ở cửa ngõ Sài Gòn, nhất là sáng thứ Bảy.",
            "Leave before 7 am or after 9 am to avoid the worst traffic leaving Saigon, especially on Saturday mornings.",
            "Выезжайте до 7 утра или после 9, чтобы не попасть в пробки на выезде из Хошимина, особенно в субботу утром.",
        ),
    },
    "hcm-dl": {
        "intro": (
            "Hành trình từ Sài Gòn lên Đà Lạt đi qua vùng đồi chè Bảo Lộc rồi vượt đèo Bảo Lộc lên cao nguyên, không khí mát dần theo từng khúc cua. Đây là chuyến đi dài nên xe riêng giúp cả nhà nghỉ chân thoải mái, ăn trưa đúng giờ. Khách thường là gia đình, cặp đôi đi trăng mật và du khách muốn đổi gió khỏi cái nóng thành phố.",
            "The road from Saigon to Da Lat climbs through the tea hills of Bao Loc and over the Bao Loc pass onto the highlands, getting cooler with every bend. It is a long day, so a private car lets you stop when you like and eat lunch properly. Families, honeymooners and anyone escaping the city heat take this trip.",
            "Дорога из Хошимина в Далат идёт через чайные холмы Баолока и перевал Баолок на плато, и с каждым поворотом становится прохладнее. Поездка долгая, поэтому в отдельной машине удобно останавливаться, когда хочется, и спокойно пообедать. Этот маршрут выбирают семьи, молодожёны и все, кто хочет сбежать от городской жары.",
        ),
        "stops": [
            ("Đồi chè Bảo Lộc: uống trà, chụp ảnh giữa nương chè", "Bao Loc tea hills: tea tasting among the plantations", "Чайные холмы Баолока: дегустация чая среди плантаций"),
            ("Thác Dambri: thác cao gần Bảo Lộc, rẽ thêm một đoạn", "Dambri waterfall: tall falls near Bao Loc, short detour", "Водопад Дамбри: высокий водопад у Баолока, небольшой крюк"),
            ("Thác Datanla: ngay đèo Prenn, cửa ngõ vào Đà Lạt", "Datanla waterfall: right on the Prenn pass into Da Lat", "Водопад Датанла: прямо на перевале Прен у въезда в Далат"),
        ],
        "tip": (
            "Đèo Bảo Lộc nhiều khúc cua, ai dễ say xe nên uống thuốc trước khi đi và báo tài xế dừng nghỉ khi cần.",
            "The Bao Loc pass is full of bends, so take motion sickness tablets beforehand and ask the driver to stop whenever you need.",
            "На перевале Баолок много серпантинов: если вас укачивает, примите таблетку заранее и просите водителя остановиться, когда нужно.",
        ),
    },
    "hcm-vt": {
        "intro": (
            "Vũng Tàu là bãi biển gần Sài Gòn nhất, đi theo cao tốc Biên Hòa – Vũng Tàu và quốc lộ 51 nên chỉ một buổi là tới. Tuyến này rất hợp cho chuyến nghỉ cuối tuần của gia đình, nhóm bạn hay công ty, đi về trong ngày cũng được. Xe đón tận nhà, chở thẳng tới khách sạn hoặc quán hải sản bạn chọn.",
            "Vung Tau is the closest beach to Saigon, reached via the Bien Hoa – Vung Tau expressway and Highway 51, so you arrive well before lunch. It is a favourite weekend escape for families, groups of friends and company outings, and works as a day trip too. We pick you up at home and drop you at your hotel or seafood restaurant.",
            "Вунгтау: ближайший к Хошимину пляж, дорога идёт по трассе Бьенхоа – Вунгтау и шоссе 51, так что к обеду вы уже у моря. Это любимое направление на выходные для семей, друзей и корпоративных поездок, можно съездить и на один день. Заберём из дома и довезём до отеля или рыбного ресторана.",
        ),
        "stops": [
            ("Tượng Chúa Kitô Vua: trên núi Nhỏ, nhìn toàn cảnh biển", "Christ the King statue: on Small Mountain, sweeping sea views", "Статуя Христа: на горе Нюинё, вид на всё побережье"),
            ("Hải đăng Vũng Tàu: ngọn hải đăng cổ trên đỉnh núi", "Vung Tau lighthouse: historic lighthouse on the hilltop", "Маяк Вунгтау: старинный маяк на вершине холма"),
            ("Bãi Sau: bãi tắm dài, nhiều quán hải sản", "Back Beach: long swimming beach lined with seafood spots", "Пляж Байшау: длинный пляж и много рыбных ресторанов"),
        ],
        "tip": (
            "Chiều Chủ nhật và ngày lễ đường về Sài Gòn rất đông, nên về sớm trước 14 giờ hoặc sau 19 giờ.",
            "Sunday afternoons and public holidays bring heavy traffic back to Saigon, so head back before 2 pm or after 7 pm.",
            "В воскресенье днём и в праздники дорога обратно в Хошимин забита, лучше выезжать до 14:00 или после 19:00.",
        ),
    },
    "hcm-nt": {
        "intro": (
            "Cao tốc Bắc – Nam giúp chặng Sài Gòn – Nha Trang ngắn hơn hẳn, đường đi qua Phan Thiết, những cánh đồng nho và tháp Chàm ở Ninh Thuận rồi chạy dọc vùng biển Cam Ranh. Đi xe riêng, cả nhà có thể dừng ăn trưa, nghỉ chân tùy ý. Tuyến hợp với gia đình đông người, khách mang nhiều hành lý hoặc ngại bay.",
            "The North–South expressway has shortened the Saigon to Nha Trang drive considerably. The route passes Phan Thiet, the vineyards and Cham towers of Ninh Thuan, then runs along the coast near Cam Ranh. In a private car you stop for lunch and breaks whenever you like. It suits larger families, travellers with lots of luggage and anyone who would rather not fly.",
            "Скоростная трасса Север – Юг заметно сократила путь из Хошимина в Нячанг. Дорога идёт мимо Фантхьета, виноградников и чамских башен провинции Ниньтхуан, а затем вдоль побережья у Камрани. В отдельной машине можно остановиться на обед и отдых, когда удобно. Маршрут подходит большим семьям, туристам с багажом и тем, кто не любит летать.",
        ),
        "stops": [
            ("Phan Thiết: nghỉ trưa, ăn hải sản hoặc bánh căn", "Phan Thiet: lunch break with fresh seafood", "Фантхьет: обед со свежими морепродуктами"),
            ("Tháp Pô Klong Garai: cụm tháp Chàm cổ ở Phan Rang", "Po Klong Garai: ancient Cham towers at Phan Rang", "По Клонг Гарай: древние чамские башни в Фанранге"),
            ("Vườn nho Ninh Thuận: thử nho tươi, rượu nho địa phương", "Ninh Thuan vineyards: fresh grapes and local wine", "Виноградники Ниньтхуана: свежий виноград и местное вино"),
        ],
        "tip": (
            "Nên đi sớm khoảng 5–6 giờ sáng để ra khỏi Sài Gòn trước giờ cao điểm và tới Nha Trang kịp nhận phòng buổi chiều.",
            "Set off around 5–6 am to clear Saigon before rush hour and reach Nha Trang in time for afternoon check-in.",
            "Выезжайте около 5–6 утра, чтобы покинуть Хошимин до часа пик и успеть к заселению в Нячанге после обеда.",
        ),
    },
    "hcm-cxr": {
        "intro": (
            "Tuyến này dành cho khách cần ra sân bay Cam Ranh hoặc từ sân bay về Sài Gòn bằng đường bộ, chẳng hạn khi vé bay đẹp hơn ở Cam Ranh hay muốn ghé dọc đường. Xe chạy cao tốc Bắc – Nam qua Phan Thiết, Phan Rang rồi vào sân bay mà không cần đi qua trung tâm Nha Trang. Khi đón ở sân bay, tài xế theo dõi chuyến bay và chờ nếu trễ.",
            "This route is for travellers heading to Cam Ranh Airport from Saigon by road, or the other way, for instance when flights are better from Cam Ranh or you want stops along the way. The car takes the North–South expressway past Phan Thiet and Phan Rang straight to the airport, skipping central Nha Trang. On arrivals the driver tracks your flight and waits if it is late.",
            "Маршрут для тех, кому нужно добраться из Хошимина в аэропорт Камрань по земле или обратно, например когда рейсы из Камрани удобнее или хочется остановок в пути. Машина идёт по трассе Север – Юг мимо Фантхьета и Фанранга прямо в аэропорт, минуя центр Нячанга. При встрече водитель следит за рейсом и подождёт, если он задерживается.",
        ),
        "stops": [
            ("Phan Thiết: nghỉ trưa giữa chặng", "Phan Thiet: halfway lunch break", "Фантхьет: обед на полпути"),
            ("Đồng muối Cà Ná: ruộng muối trắng sát biển", "Ca Na salt fields: white salt flats beside the sea", "Соляные поля Кана: белые солончаки у самого моря"),
            ("Tháp Pô Klong Garai: tháp Chàm cổ ở Phan Rang", "Po Klong Garai: ancient Cham towers at Phan Rang", "По Клонг Гарай: древние чамские башни в Фанранге"),
        ],
        "tip": (
            "Nếu đi ra sân bay, nên tính đến nơi trước giờ bay ít nhất 2 tiếng rưỡi vì đường dài khó lường kẹt xe.",
            "When driving to catch a flight, plan to arrive at least two and a half hours before departure, as traffic on a long road is hard to predict.",
            "Если едете на рейс, закладывайте прибытие в аэропорт минимум за 2,5 часа до вылета: на длинной дороге пробки непредсказуемы.",
        ),
    },
    "hcm-ct": {
        "intro": (
            "Chuyến xuống Cần Thơ đưa bạn vào giữa miền Tây sông nước, theo cao tốc Trung Lương – Mỹ Thuận rồi vượt sông Tiền, sông Hậu qua những cây cầu lớn. Hai bên là ruộng lúa, vườn cây trái và kênh rạch. Tuyến này hợp với khách đi chợ nổi, thăm người thân dịp lễ Tết hay công tác.",
            "The drive to Can Tho takes you into the heart of the Mekong Delta, along the Trung Luong – My Thuan expressway and over the big bridges across the Tien and Hau rivers. Rice fields, orchards and canals line the way. It suits visitors coming for the floating markets, families visiting relatives at Tet and business travellers.",
            "Поездка в Кантхо ведёт в самое сердце дельты Меконга: по трассе Чунгльонг – Митхуан и через большие мосты над рукавами реки Тьен и Хау. Вдоль дороги рисовые поля, фруктовые сады и каналы. Маршрут подходит тем, кто едет на плавучие рынки, к родственникам на праздники или в командировку.",
        ),
        "stops": [
            ("Chùa Vĩnh Tràng: ngôi chùa lớn, kiến trúc đẹp ở Mỹ Tho", "Vinh Trang pagoda: large, ornate pagoda in My Tho", "Пагода Виньчанг: большая красивая пагода в Митхо"),
            ("Cầu Mỹ Thuận: cầu dây văng lớn bắc qua sông Tiền", "My Thuan bridge: big cable-stayed bridge over the Tien river", "Мост Митхуан: большой вантовый мост через реку Тьен"),
            ("Chợ nổi Cái Răng: họp sáng sớm trên sông ở Cần Thơ", "Cai Rang floating market: early-morning river market in Can Tho", "Плавучий рынок Кайранг: утренний рынок на реке в Кантхо"),
        ],
        "tip": (
            "Chợ nổi Cái Răng đông nhất lúc sáng sớm, nên đi Cần Thơ từ chiều hôm trước, nghỉ một đêm rồi đi chợ.",
            "Cai Rang floating market is busiest at dawn, so travel to Can Tho the afternoon before and stay overnight.",
            "Плавучий рынок Кайранг оживлённее всего на рассвете, поэтому лучше приехать в Кантхо накануне днём и переночевать.",
        ),
    },
    "hcm-bt": {
        "intro": (
            "Bến Tre là xứ dừa nằm ngay bên kia sông Tiền, đi qua Mỹ Tho rồi qua cầu Rạch Miễu là tới. Chuyến đi ngắn, hợp để về quê, đi trong ngày hoặc đưa khách nước ngoài trải nghiệm miệt vườn, đi xuồng trong rạch dừa nước. Xe đón tận nhà ở Sài Gòn và chờ bạn tham quan nếu đặt khứ hồi.",
            "Ben Tre is coconut country just across the Tien river, reached through My Tho and over the Rach Mieu bridge. It is a short trip, ideal for a day out, a visit home or showing overseas guests the orchards and the small canals lined with water coconut palms. We collect you in Saigon and, on a return booking, wait while you explore.",
            "Бенче: кокосовый край сразу за рекой Тьен, дорога идёт через Митхо и мост Ратьмьеу. Поездка короткая, отлично подходит на один день или чтобы показать гостям сады и узкие каналы среди ниповых пальм. Заберём вас в Хошимине, а при заказе туда и обратно водитель подождёт, пока вы гуляете.",
        ),
        "stops": [
            ("Chùa Vĩnh Tràng: chùa cổ nổi tiếng ở Mỹ Tho", "Vinh Trang pagoda: well-known old pagoda in My Tho", "Пагода Виньчанг: известная старинная пагода в Митхо"),
            ("Cồn Thới Sơn: đi xuồng, nghe đờn ca tài tử", "Thoi Son islet: rowing boats and traditional folk music", "Остров Тхойшон: лодки по каналам и народная музыка"),
            ("Lò kẹo dừa Bến Tre: xem làm kẹo, mua làm quà", "Ben Tre coconut candy workshops: watch it made, buy gifts", "Мастерские кокосовых конфет: посмотреть и купить в подарок"),
        ],
        "tip": (
            "Nên đi sáng sớm để tham quan lúc trời còn mát và về Sài Gòn trước giờ tan tầm chiều.",
            "Go early in the morning to explore while it is cool and get back to Saigon before the evening rush.",
            "Выезжайте рано утром, чтобы гулять по прохладе и вернуться в Хошимин до вечернего часа пик.",
        ),
    },
    "hcm-ht": {
        "intro": (
            "Hồ Tràm là dải biển nghỉ dưỡng yên tĩnh của Bà Rịa – Vũng Tàu, nơi có nhiều resort lớn như The Grand Hồ Tràm. Đường đi qua Bà Rịa rồi men theo con đường ven biển với rừng và cát trắng. Khách chủ yếu là gia đình nghỉ cuối tuần, khách chơi golf và đoàn công ty đi team building.",
            "Ho Tram is a quiet stretch of resort coastline in Ba Ria – Vung Tau, home to large resorts such as The Grand Ho Tram. The drive goes through Ba Ria and then along a coastal road of forest and white sand. Most guests are families on a weekend break, golfers and company groups, dropped right at the resort lobby.",
            "Хотрам: спокойное курортное побережье провинции Бариа – Вунгтау с крупными отелями вроде The Grand Ho Tram. Дорога идёт через Бариа, а затем вдоль моря среди леса и белого песка. Чаще всего сюда едут семьи на выходные, любители гольфа и корпоративные группы, а мы довозим прямо до лобби отеля.",
        ),
        "stops": [
            ("Long Hải: bãi biển và Dinh Cô linh thiêng", "Long Hai: beach town with the Dinh Co temple", "Лонгхай: пляж и почитаемый храм Зинько"),
            ("Bãi biển Hồ Cốc: bãi cát hoang sơ cạnh rừng", "Ho Coc beach: unspoilt sand backed by forest", "Пляж Хокок: дикий пляж у самого леса"),
            ("Suối khoáng nóng Bình Châu: tắm khoáng, luộc trứng", "Binh Chau hot springs: mineral baths, boil eggs in springs", "Горячие источники Биньчяу: минеральные ванны"),
        ],
        "tip": (
            "Sáng thứ Bảy đường ra khỏi Sài Gòn rất đông, nên đặt xe đi tối thứ Sáu hoặc trước 7 giờ sáng.",
            "Saturday mornings are congested leaving Saigon, so book a Friday evening ride or leave before 7 am.",
            "В субботу утром выезд из Хошимина перегружен, лучше ехать в пятницу вечером или до 7 утра.",
        ),
    },
    "hcm-pm": {
        "intro": (
            "Cảng Phú Mỹ là nơi nhiều tàu du lịch quốc tế cập bến khi ghé Việt Nam, cách trung tâm Sài Gòn một đoạn khá xa. Xe riêng giúp hành khách tàu biển vào thành phố tham quan rồi về tàu đúng giờ, hoặc chuyển từ khách sạn ra cảng để lên tàu. Tài xế đón ngay khu vực cảng và chở thẳng tới nơi bạn muốn.",
            "Phu My is where many international cruise ships dock in southern Vietnam, a fair distance from central Saigon. A private car lets cruise passengers spend the day in the city and be back on board on time, or get from a Saigon hotel to the ship. The driver meets you at the port and takes you straight where you want to go.",
            "Порт Фу Ми: место стоянки многих круизных лайнеров на юге Вьетнама, довольно далеко от центра Хошимина. Отдельная машина позволяет пассажирам круиза провести день в городе и вовремя вернуться на борт или доехать из отеля до лайнера. Водитель встретит вас в порту и отвезёт прямо туда, куда нужно.",
        ),
        "stops": [
            ("Dinh Độc Lập: di tích lịch sử giữa trung tâm", "Independence Palace: landmark of modern Vietnamese history", "Дворец Независимости: символ новейшей истории Вьетнама"),
            ("Bưu điện Thành phố: kiến trúc Pháp cổ điển", "Saigon Central Post Office: classic French-era building", "Центральный почтамт: здание французской эпохи"),
            ("Chợ Bến Thành: mua quà, ăn món Việt", "Ben Thanh Market: souvenirs and Vietnamese street food", "Рынок Бентхань: сувениры и вьетнамская еда"),
        ],
        "tip": (
            "Hãy hẹn giờ về cảng sớm hơn giờ tàu yêu cầu có mặt ít nhất 1 tiếng, vì đường từ Sài Gòn ra Phú Mỹ có thể kẹt bất ngờ.",
            "Plan to be back at the port at least an hour before the ship's all-aboard time, as traffic between Saigon and Phu My can build up unexpectedly.",
            "Планируйте вернуться в порт минимум за час до окончания посадки на лайнер: дорога от Хошимина до Фу Ми может внезапно встать в пробку.",
        ),
    },
    "cxr-nt": {
        "intro": (
            "Từ sân bay Cam Ranh vào Nha Trang, xe chạy trên đại lộ Nguyễn Tất Thành ven biển, ngang qua Bãi Dài với hàng loạt resort. Đây là chặng ngắn nhưng đẹp, biển xanh hiện ra ngay khi rời sân bay. Phần lớn là khách vừa hạ cánh đi nghỉ biển, gia đình có trẻ nhỏ và khách cần ra sân bay đúng giờ.",
            "From Cam Ranh Airport to Nha Trang the car follows the coastal Nguyen Tat Thanh boulevard past Bai Dai beach and its resorts. It is a short but scenic ride, with blue sea in view almost as soon as you leave the terminal. Most riders are holidaymakers fresh off the plane, families with small children and guests heading back for their flight.",
            "Из аэропорта Камрань в Нячанг машина идёт по прибрежному проспекту Нгуен Тат Тхань мимо пляжа Бай Зай и его курортов. Дорога короткая, но красивая: море видно почти сразу после выезда из аэропорта. Чаще всего это туристы прямо с самолёта, семьи с маленькими детьми и гости, которые едут обратно на рейс.",
        ),
        "stops": [
            ("Bãi Dài: bãi biển dài, cát trắng ngay gần sân bay", "Bai Dai: long white-sand beach right by the airport", "Пляж Бай Зай: длинный белый пляж рядом с аэропортом"),
            ("Đầm Thủy Triều: nhà hàng hải sản bên đầm", "Thuy Trieu lagoon: seafood restaurants by the water", "Лагуна Тхуйчиеу: рыбные рестораны у воды"),
            ("Tháp Bà Ponagar: tháp Chàm cổ ở Nha Trang", "Po Nagar towers: ancient Cham temple in Nha Trang", "Башни По Нагар: древний чамский храм в Нячанге"),
        ],
        "tip": (
            "Bạn chỉ cần gửi số hiệu chuyến bay, tài xế sẽ theo dõi giờ hạ cánh và chờ nếu chuyến bay bị trễ.",
            "Just send your flight number; the driver tracks the landing time and waits if the flight is delayed.",
            "Просто пришлите номер рейса: водитель отследит время посадки и подождёт, если рейс задержится.",
        ),
    },
    "cxr-dl": {
        "intro": (
            "Từ sân bay Cam Ranh lên thẳng Đà Lạt theo quốc lộ 27C qua đèo Khánh Lê, không cần vòng vào Nha Trang. Con đèo dài xuyên rừng nguyên sinh của Vườn quốc gia Bidoup – Núi Bà, càng lên cao càng mát và nhiều mây. Tuyến hợp với khách bay vào Cam Ranh muốn lên cao nguyên ngay, gia đình và cặp đôi.",
            "This route goes straight from Cam Ranh Airport up to Da Lat on Highway 27C over the Khanh Le pass, with no detour through Nha Trang. The long pass winds through the old-growth forest of Bidoup – Nui Ba National Park, getting cooler and cloudier as you climb. It suits travellers landing at Cam Ranh who want the highlands straight away.",
            "Маршрут ведёт из аэропорта Камрань прямо в Далат по шоссе 27C через перевал Кханьле, без заезда в Нячанг. Длинный перевал петляет по реликтовому лесу национального парка Бидуп – Нуйба, и чем выше, тем прохладнее и облачнее. Подходит тем, кто прилетает в Камрань и хочет сразу подняться в горы.",
        ),
        "stops": [
            ("Đèo Khánh Lê: điểm dừng ngắm núi rừng và mây", "Khanh Le pass: viewpoints over forested mountains and clouds", "Перевал Кханьле: смотровые точки над лесом и облаками"),
            ("Vườn quốc gia Bidoup – Núi Bà: rừng thông, rừng nguyên sinh", "Bidoup – Nui Ba National Park: pine and primary forest", "Нацпарк Бидуп – Нуйба: сосны и первичный лес"),
            ("Hồ Xuân Hương: hồ giữa trung tâm Đà Lạt", "Xuan Huong lake: the lake at the heart of Da Lat", "Озеро Сюанхыонг: озеро в самом центре Далата"),
        ],
        "tip": (
            "Mùa mưa (khoảng tháng 10–12) đèo Khánh Lê có thể sạt lở, nên kiểm tra tình hình đường trước và đi vào ban ngày.",
            "In the rainy season (roughly October to December) the Khanh Le pass can have landslides, so check conditions first and travel in daylight.",
            "В сезон дождей (примерно октябрь – декабрь) на перевале Кханьле бывают оползни: уточните состояние дороги и езжайте днём.",
        ),
    },
    "cxr-mn": {
        "intro": (
            "Từ sân bay Cam Ranh vào Mũi Né, xe chạy cao tốc ven biển qua Phan Rang, vùng đất nắng gió với ruộng nho, đồng muối và tháp Chàm. Không cần bay vào Sài Gòn rồi đi ngược ra, bạn đến biển Mũi Né gọn trong buổi. Tuyến hợp với khách quốc tế, người đi lướt ván diều và gia đình nghỉ dưỡng.",
            "From Cam Ranh Airport to Mui Ne the car takes the coastal expressway through Phan Rang, a dry, windy land of vineyards, salt fields and Cham towers. Instead of flying into Saigon and doubling back, you reach the Mui Ne beaches in half a day. It suits international visitors, kitesurfers and families heading for a resort stay.",
            "Из аэропорта Камрань в Муйне машина идёт по прибрежной трассе через Фанранг, солнечный и ветреный край виноградников, солончаков и чамских башен. Не нужно лететь в Хошимин и ехать обратно: до пляжей Муйне доберётесь за полдня. Маршрут подходит иностранным туристам, кайтсёрферам и семьям на курортный отдых.",
        ),
        "stops": [
            ("Vườn nho Ninh Thuận: thử nho tươi tại vườn", "Ninh Thuan vineyards: taste grapes straight from the vine", "Виноградники Ниньтхуана: виноград прямо с лозы"),
            ("Tháp Pô Klong Garai: tháp Chàm cổ ở Phan Rang", "Po Klong Garai: ancient Cham towers at Phan Rang", "По Клонг Гарай: древние чамские башни в Фанранге"),
            ("Đồi cát Mũi Né: ngắm hoàng hôn trên đồi cát", "Mui Ne sand dunes: sunset over the dunes", "Дюны Муйне: закат над песками"),
        ],
        "tip": (
            "Tài xế theo dõi chuyến bay nên bạn không lo trễ giờ; nếu đến chiều, có thể ghé đồi cát ngắm hoàng hôn trước khi về khách sạn.",
            "The driver tracks your flight, and if you land in the afternoon you can stop at the dunes for sunset before checking in.",
            "Водитель следит за рейсом, а если прилетаете днём, можно заехать на дюны к закату перед заселением.",
        ),
    },
    "mn-dl": {
        "intro": (
            "Từ biển Mũi Né lên Đà Lạt, xe rời vùng cát nắng để leo lên cao nguyên qua đèo và hồ thủy điện Đại Ninh. Chỉ trong vài tiếng, cảnh vật đổi từ đồi cát, thanh long sang rừng thông và nông trại rau hoa. Đây là tuyến quen thuộc của khách đi kết hợp biển và núi, nhất là gia đình và du khách ba lô.",
            "From the Mui Ne coast to Da Lat the car leaves the sun and sand behind and climbs to the highlands past the Dai Ninh pass and reservoir. In a few hours the scenery shifts from dunes and dragon fruit to pine forest and flower farms. It is a classic leg for travellers combining beach and mountains, especially families and backpackers.",
            "Из Муйне в Далат машина оставляет позади солнце и песок и поднимается в горы через перевал и водохранилище Дайнинь. За несколько часов дюны и питахайя сменяются сосновыми лесами и цветочными фермами. Это классический маршрут для тех, кто совмещает море и горы, особенно для семей и самостоятельных путешественников.",
        ),
        "stops": [
            ("Đèo Đại Ninh: cung đường đẹp lên cao nguyên", "Dai Ninh pass: scenic climb onto the plateau", "Перевал Дайнинь: живописный подъём на плато"),
            ("Hồ thủy điện Đại Ninh: mặt hồ rộng giữa đồi", "Dai Ninh reservoir: wide lake among the hills", "Водохранилище Дайнинь: широкое озеро среди холмов"),
            ("Thác Pongour: thác nhiều tầng, rẽ thêm một đoạn", "Pongour waterfall: wide tiered falls, a short detour", "Водопад Понгур: широкий каскад, небольшой крюк"),
        ],
        "tip": (
            "Nên đi buổi sáng vì chiều trên cao nguyên hay có mưa và sương mù, và ai dễ say xe nên chuẩn bị thuốc trước.",
            "Travel in the morning, as afternoons in the highlands often bring rain and fog, and bring motion sickness tablets if you need them.",
            "Езжайте утром: после обеда в горах часто дождь и туман, а если укачивает, возьмите таблетки заранее.",
        ),
    },
    "mn-vt": {
        "intro": (
            "Tuyến Mũi Né – Vũng Tàu men theo bờ biển phía Nam, qua La Gi, Hồ Tràm và Long Hải, nhiều đoạn chạy giữa rừng và biển. Đây là cách nối hai điểm biển mà không phải vòng về Sài Gòn. Khách thường là du khách đi dọc bờ biển, gia đình muốn đổi chỗ nghỉ và nhóm bạn thích dừng lại ngắm cảnh.",
            "The Mui Ne to Vung Tau route hugs the southern coast through La Gi, Ho Tram and Long Hai, often running between forest and sea. It links the two beach towns without going back through Saigon. It is popular with travellers working their way along the coast, families switching resorts and friends who like to stop for the views.",
            "Маршрут Муйне – Вунгтау идёт вдоль южного побережья через Лаги, Хотрам и Лонгхай, местами между лесом и морем. Так можно переехать с одного курорта на другой, не возвращаясь через Хошимин. Его выбирают те, кто путешествует вдоль побережья, семьи, меняющие отель, и компании, которые любят останавливаться ради видов.",
        ),
        "stops": [
            ("Hải đăng Kê Gà: ngọn hải đăng cổ trên mũi đá", "Ke Ga lighthouse: old lighthouse on a rocky cape", "Маяк Кэга: старинный маяк на скалистом мысе"),
            ("Bãi biển Hồ Cốc: bãi biển hoang sơ cạnh rừng", "Ho Coc beach: unspoilt beach backed by forest", "Пляж Хокок: дикий пляж у леса"),
            ("Long Hải: Dinh Cô và quán hải sản", "Long Hai: the Dinh Co temple and seafood places", "Лонгхай: храм Зинько и рыбные ресторанчики"),
        ],
        "tip": (
            "Đi buổi sáng để có thời gian ghé biển dọc đường và tới Vũng Tàu trước khi trời tối.",
            "Leave in the morning so you have time for beach stops along the way and reach Vung Tau before dark.",
            "Выезжайте утром, чтобы успеть остановиться на пляжах по пути и добраться до Вунгтау засветло.",
        ),
    },
    "mn-cr": {
        "intro": (
            "Từ Mũi Né ra khu nghỉ dưỡng Cam Ranh, xe đi qua Phan Rang và có thể rẽ theo cung đường ven biển qua vịnh Vĩnh Hy, một trong những đoạn đường biển đẹp nhất miền Trung. Cuối hành trình là dải resort Bãi Dài yên tĩnh. Tuyến hợp với cặp đôi, gia đình chuyển resort và khách thích ngắm cảnh.",
            "From Mui Ne to the Cam Ranh resort strip the car passes Phan Rang and can take the coastal road by Vinh Hy bay, one of the loveliest seaside drives in central Vietnam. The trip ends at the quiet resorts of Bai Dai. It suits couples, families moving between resorts and anyone who enjoys a scenic drive.",
            "Из Муйне к курортам Камрани машина проходит через Фанранг и может свернуть на прибрежную дорогу у бухты Виньхи, одну из самых красивых морских дорог центрального Вьетнама. В конце пути тихие отели пляжа Бай Зай. Маршрут подходит парам, семьям, меняющим отель, и любителям живописных дорог.",
        ),
        "stops": [
            ("Tháp Pô Klong Garai: tháp Chàm cổ ở Phan Rang", "Po Klong Garai: ancient Cham towers at Phan Rang", "По Клонг Гарай: древние чамские башни в Фанранге"),
            ("Vịnh Vĩnh Hy: vịnh biển xanh giữa núi", "Vinh Hy bay: turquoise bay ringed by mountains", "Бухта Виньхи: бирюзовая бухта среди гор"),
            ("Hang Rái: bãi đá san hô cổ trong Vườn quốc gia Núi Chúa", "Hang Rai: ancient coral rocks in Nui Chua National Park", "Ханг Рай: древние коралловые скалы в парке Нуйчуа"),
        ],
        "tip": (
            "Nếu muốn đi cung ven biển Vĩnh Hy, hãy báo trước khi đặt xe vì đường dài hơn và cần thêm thời gian dừng chụp ảnh.",
            "If you want the coastal road via Vinh Hy, mention it when booking, as it is longer and you will want time for photo stops.",
            "Если хотите ехать прибрежной дорогой через Виньхи, скажите об этом при заказе: путь длиннее и понадобится время на фотостопы.",
        ),
    },
    "mn-nt": {
        "intro": (
            "Tuyến Mũi Né – Nha Trang nối hai thành phố biển nổi tiếng, chủ yếu đi cao tốc qua Phan Rang nên khá nhẹ nhàng. Dọc đường là đồng muối, ruộng nho và những ngọn tháp Chàm giữa vùng đất khô nắng. Đây là chặng quen thuộc của du khách đi dọc Việt Nam, gia đình và khách Nga nghỉ dài ngày.",
            "The Mui Ne to Nha Trang route links two famous beach towns, mostly on the expressway through Phan Rang, so it is an easy ride. Along the way you see salt fields, vineyards and Cham towers rising from the dry, sunny landscape. It is a standard leg for travellers touring Vietnam, families and long-stay holidaymakers.",
            "Маршрут Муйне – Нячанг соединяет два известных курорта, большей частью по скоростной трассе через Фанранг, поэтому ехать легко. По пути солончаки, виноградники и чамские башни среди сухой солнечной равнины. Это привычный отрезок для тех, кто путешествует по Вьетнаму, для семей и для туристов, отдыхающих подолгу.",
        ),
        "stops": [
            ("Đồng muối Cà Ná: ruộng muối trắng sát biển", "Ca Na salt fields: white salt flats beside the sea", "Соляные поля Кана: белые солончаки у моря"),
            ("Tháp Pô Klong Garai: tháp Chàm cổ ở Phan Rang", "Po Klong Garai: ancient Cham towers at Phan Rang", "По Клонг Гарай: древние чамские башни в Фанранге"),
            ("Vịnh Vĩnh Hy: rẽ ra biển nếu muốn ngắm cảnh", "Vinh Hy bay: a coastal detour for the views", "Бухта Виньхи: крюк к морю ради видов"),
        ],
        "tip": (
            "Đi buổi sáng sẽ đỡ nắng gắt vùng Ninh Thuận và tới Nha Trang kịp nhận phòng.",
            "A morning departure avoids the harshest Ninh Thuan sun and gets you to Nha Trang in time to check in.",
            "Выезд утром поможет избежать самого жаркого солнца Ниньтхуана и успеть к заселению в Нячанге.",
        ),
    },
    "dl-cr": {
        "intro": (
            "Từ Đà Lạt, xe đổ đèo Khánh Lê xuống biển rồi đi thẳng vào khu nghỉ dưỡng Cam Ranh, nơi có Bãi Dài và các resort ven biển. Chỉ trong một buổi, bạn đi từ rừng thông se lạnh xuống bãi cát trắng nắng ấm. Tuyến hợp với gia đình, cặp đôi kết hợp núi và biển, hoặc khách muốn ở gần sân bay.",
            "From Da Lat the car descends the Khanh Le pass to the coast and heads straight for the Cam Ranh resort area, home to Bai Dai beach and its seaside resorts. In one morning you go from cool pine forest to warm white sand. It suits families and couples pairing mountains with beach, or guests who want to stay near the airport.",
            "Из Далата машина спускается по перевалу Кханьле к морю и едет прямо в курортную зону Камрани с пляжем Бай Зай и прибрежными отелями. За одно утро вы попадаете из прохладного соснового леса на тёплый белый песок. Маршрут подходит семьям и парам, совмещающим горы и море, и тем, кто хочет жить ближе к аэропорту.",
        ),
        "stops": [
            ("Đèo Khánh Lê: ngắm núi rừng Bidoup – Núi Bà", "Khanh Le pass: views over Bidoup – Nui Ba forests", "Перевал Кханьле: виды на леса Бидуп – Нуйба"),
            ("Khánh Vĩnh: thị trấn chân đèo, nghỉ chân uống nước", "Khanh Vinh: town at the foot of the pass, a rest stop", "Кханьвинь: городок у подножия перевала, место для отдыха"),
            ("Bãi Dài: bãi biển dài, nhiều resort cao cấp", "Bai Dai: long beach lined with upscale resorts", "Пляж Бай Зай: длинный пляж с дорогими курортами"),
        ],
        "tip": (
            "Đèo Khánh Lê dài và nhiều khúc cua, nên đi buổi sáng khi trời quang và chuẩn bị thuốc chống say xe nếu cần.",
            "The Khanh Le pass is long and twisty, so go in the morning while it is clear and take motion sickness tablets if needed.",
            "Перевал Кханьле длинный и извилистый: езжайте утром, пока ясно, и при необходимости возьмите таблетки от укачивания.",
        ),
    },
    "dl-nt": {
        "intro": (
            "Từ Đà Lạt về Nha Trang theo quốc lộ 27C, xe vượt đèo Khánh Lê qua khu vực Hòn Giao, một trong những cung đèo đẹp nhất Việt Nam. Đường xuyên rừng nguyên sinh, nhiều đoạn mây phủ ngang xe, rồi đổ dần xuống đồng bằng ven biển. Đây là tuyến phổ biến của khách đi kết hợp Đà Lạt và Nha Trang.",
            "From Da Lat to Nha Trang on Highway 27C the car crosses the Khanh Le pass around Hon Giao, one of the most beautiful mountain roads in Vietnam. It winds through primary forest, often with clouds drifting at road level, before dropping to the coastal plain. It is the go-to route for travellers combining Da Lat and Nha Trang.",
            "Из Далата в Нячанг по шоссе 27C машина проходит перевал Кханьле в районе горы Хонзяо, одну из самых красивых горных дорог Вьетнама. Дорога вьётся через первичный лес, облака часто стелются прямо на уровне машины, а затем спускается к побережью. Это самый популярный маршрут для тех, кто совмещает Далат и Нячанг.",
        ),
        "stops": [
            ("Làng Cù Lần: làng sinh thái giữa rừng thông Lạc Dương", "Cu Lan village: eco village in the Lac Duong pine forest", "Деревня Кулан: эко-деревня в сосновом лесу Лакзыонг"),
            ("Hòn Giao: đỉnh đèo, điểm ngắm mây và núi rừng", "Hon Giao: top of the pass, views of clouds and forest", "Хонзяо: вершина перевала, вид на облака и лес"),
            ("Tháp Bà Ponagar: tháp Chàm cổ khi vào Nha Trang", "Po Nagar towers: ancient Cham temple on arrival in Nha Trang", "Башни По Нагар: древний чамский храм при въезде в Нячанг"),
        ],
        "tip": (
            "Đèo Khánh Lê nhiều khúc cua và hay sạt lở mùa mưa (khoảng tháng 10–12), nên đi buổi sáng và uống thuốc chống say xe trước nếu cần.",
            "The Khanh Le pass is very winding and prone to landslides in the rainy season (roughly October to December), so travel in the morning and take motion sickness tablets beforehand if needed.",
            "Перевал Кханьле очень извилистый и в сезон дождей (примерно октябрь – декабрь) бывают оползни: езжайте утром и заранее примите таблетку от укачивания, если нужно.",
        ),
    },
    "nt-py": {
        "intro": (
            "Từ Nha Trang ra Phú Yên, xe đi dọc bờ biển phía Bắc Khánh Hòa, qua hầm Đèo Cả rồi vào vùng biển hoang sơ của Phú Yên. Dọc đường có vịnh Đại Lãnh, Mũi Điện và gành đá độc đáo. Tuyến hợp với khách muốn khám phá Phú Yên, đi trong ngày hoặc về quê, và gia đình thích nơi yên tĩnh.",
            "From Nha Trang to Phu Yen the car follows the coast of northern Khanh Hoa, through the Ca pass tunnel and into the unspoilt seaside of Phu Yen. Along the way are Dai Lanh bay, Mui Dien cape and striking rock formations. It suits travellers exploring Phu Yen, day trips, visits home and families who like quiet places.",
            "Из Нячанга в Фуйен машина идёт вдоль северного побережья Кханьхоа, через тоннель перевала Ка, в нетронутые морские места провинции Фуйен. По пути бухта Дайлань, мыс Мюйдьен и необычные скальные берега. Маршрут подходит тем, кто хочет открыть для себя Фуйен, для поездки на день и для семей, любящих тишину.",
        ),
        "stops": [
            ("Biển Đại Lãnh: bãi cát trắng, nước trong", "Dai Lanh beach: white sand and clear water", "Пляж Дайлань: белый песок и прозрачная вода"),
            ("Mũi Điện: cực Đông đất liền, ngọn hải đăng cổ", "Mui Dien: easternmost mainland point, old lighthouse", "Мыс Мюйдьен: самая восточная точка материка, старый маяк"),
            ("Gành Đá Đĩa: bãi đá bazan hình lục giác", "Ganh Da Dia: hexagonal basalt columns by the sea", "Ганьдадиа: шестигранные базальтовые столбы у моря"),
        ],
        "tip": (
            "Gành Đá Đĩa và Mũi Điện nằm hai phía Tuy Hòa, nên báo trước khi đặt xe nếu muốn ghé để tài xế sắp xếp lộ trình.",
            "Ganh Da Dia and Mui Dien lie on opposite sides of Tuy Hoa, so mention them when booking so the driver can plan the route.",
            "Ганьдадиа и Мюйдьен находятся по разные стороны от Туихоа, поэтому скажите о них при заказе, чтобы водитель спланировал маршрут.",
        ),
    },
    "nt-qn": {
        "intro": (
            "Tuyến Nha Trang – Quy Nhơn chạy dọc bờ biển miền Trung qua Khánh Hòa, Phú Yên rồi vào Bình Định. Đây là cung đường nhiều biển đẹp, gành đá và làng chài, rất đáng để dừng lại dọc đường. Khách thường là du khách đi xuyên Việt, gia đình nghỉ hè và người muốn tới Quy Nhơn mà không phải bay.",
            "The Nha Trang to Quy Nhon route runs along the central coast through Khanh Hoa and Phu Yen into Binh Dinh. It is a stretch full of fine beaches, rocky headlands and fishing villages, well worth a few stops. It is popular with travellers touring Vietnam by road, families on summer holiday and anyone heading to Quy Nhon without flying.",
            "Маршрут Нячанг – Куинён идёт вдоль побережья центрального Вьетнама через Кханьхоа и Фуйен в провинцию Биньдинь. Это отрезок с красивыми пляжами, скалистыми мысами и рыбацкими деревнями, где стоит останавливаться. Его выбирают те, кто путешествует по Вьетнаму на машине, семьи на летнем отдыхе и все, кто хочет попасть в Куинён без перелёта.",
        ),
        "stops": [
            ("Vịnh Đại Lãnh: biển đẹp ngay sau hầm Đèo Cả", "Dai Lanh bay: beautiful beach near the Ca pass tunnel", "Бухта Дайлань: красивый пляж у тоннеля перевала Ка"),
            ("Gành Đá Đĩa: bãi đá bazan độc đáo ở Phú Yên", "Ganh Da Dia: unique basalt columns in Phu Yen", "Ганьдадиа: уникальные базальтовые столбы в Фуйене"),
            ("Kỳ Co – Eo Gió: biển xanh và vách đá ở Quy Nhơn", "Ky Co and Eo Gio: turquoise sea and cliffs near Quy Nhon", "Кико и Эозо: бирюзовое море и скалы у Куинёна"),
        ],
        "tip": (
            "Nên đi từ sáng sớm để có thời gian ghé Gành Đá Đĩa và ăn trưa dọc đường mà vẫn tới Quy Nhơn trước tối.",
            "Start early so you can visit Ganh Da Dia and stop for lunch along the way while still reaching Quy Nhon before dark.",
            "Выезжайте пораньше, чтобы заехать на Ганьдадиа и пообедать в пути, но добраться до Куинёна засветло.",
        ),
    },
    "dl-py": {
        "intro": (
            "Tuyến Đà Lạt – Phú Yên đưa bạn từ cao nguyên mát lạnh xuống biển rồi ngược lên phía Bắc, một hành trình dài thay đổi cảnh sắc liên tục. Xe riêng giúp bạn chủ động nghỉ ăn, dừng chụp ảnh mà không phải đổi chuyến. Khách thường là gia đình về quê, du khách đi tiếp hành trình ra miền Trung.",
            "The Da Lat to Phu Yen route takes you from the cool highlands down to the sea and then north along the coast, a long journey with constantly changing scenery. A private car means you choose when to eat and where to stop for photos, with no transfers. It suits families visiting home and travellers continuing their trip up central Vietnam.",
            "Маршрут Далат – Фуйен ведёт с прохладного плато к морю, а затем на север вдоль побережья: долгая дорога с постоянно меняющимися пейзажами. В отдельной машине вы сами решаете, где пообедать и остановиться для фото, без пересадок. Подходит семьям, едущим домой, и путешественникам, продолжающим путь по центральному Вьетнаму.",
        ),
        "stops": [
            ("Đèo Khánh Lê: đổ đèo xuyên rừng xuống biển", "Khanh Le pass: forest descent from the highlands to the coast", "Перевал Кханьле: спуск через лес с плато к морю"),
            ("Vịnh Đại Lãnh: nghỉ chân bên biển", "Dai Lanh bay: a seaside break on the way north", "Бухта Дайлань: остановка у моря по пути на север"),
            ("Gành Đá Đĩa: bãi đá bazan nổi tiếng Phú Yên", "Ganh Da Dia: Phu Yen's famous basalt columns", "Ганьдадиа: знаменитые базальтовые столбы Фуйена"),
        ],
        "tip": (
            "Đây là chặng dài có đoạn đèo núi, nên xuất phát sớm khoảng 6–7 giờ sáng và chuẩn bị thuốc chống say xe nếu cần.",
            "This is a long trip with a mountain pass, so leave early, around 6–7 am, and bring motion sickness tablets if needed.",
            "Это долгая поездка с горным перевалом: выезжайте рано, около 6–7 утра, и возьмите таблетки от укачивания, если нужно.",
        ),
    },
    "dl-qn": {
        "intro": (
            "Đà Lạt – Quy Nhơn là một trong những chặng dài nhất, đi từ rừng thông cao nguyên xuống biển rồi chạy dọc duyên hải miền Trung. Đi xe riêng, cả nhà nghỉ ăn trưa, dừng chân thoải mái thay vì chuyển nhiều chuyến xe khách. Tuyến hợp với gia đình đông người, khách nhiều hành lý và người muốn ngắm cảnh suốt dọc đường.",
            "Da Lat to Quy Nhon is one of the longest trips, leading from highland pine forest down to the sea and along the central coast. In a private car the family can stop for lunch and breaks at leisure instead of changing between buses. It suits larger families, travellers with plenty of luggage and anyone who wants to enjoy the scenery all the way.",
            "Далат – Куинён: один из самых длинных маршрутов, от сосновых лесов плато вниз к морю и дальше вдоль побережья центрального Вьетнама. В отдельной машине можно спокойно обедать и отдыхать, а не пересаживаться с автобуса на автобус. Подходит большим семьям, туристам с багажом и тем, кто хочет любоваться видами всю дорогу.",
        ),
        "stops": [
            ("Mũi Điện: cực Đông đất liền ở Phú Yên", "Mui Dien: easternmost point of the mainland, in Phu Yen", "Мыс Мюйдьен: самая восточная точка материка, Фуйен"),
            ("Gành Đá Đĩa: bãi đá bazan độc đáo", "Ganh Da Dia: unusual basalt column coastline", "Ганьдадиа: необычный базальтовый берег"),
            ("Tháp Đôi: cặp tháp Chàm cổ giữa Quy Nhơn", "Twin Towers: pair of ancient Cham towers in Quy Nhon", "Башни Тхапдой: пара древних чамских башен в Куинёне"),
        ],
        "tip": (
            "Chặng này gần trọn một ngày, nên đi từ 5–6 giờ sáng và tính một bữa trưa dọc đường để tới Quy Nhơn trước tối.",
            "This takes most of a day, so leave around 5–6 am and plan a lunch stop to reach Quy Nhon before dark.",
            "Дорога займёт почти весь день: выезжайте около 5–6 утра и запланируйте обед в пути, чтобы приехать в Куинён засветло.",
        ),
    },
    "nt-dn": {
        "intro": (
            "Nha Trang – Đà Nẵng là hành trình xuyên miền Trung dọc bờ biển, qua Phú Yên, Bình Định và Quảng Ngãi. Đường dài nên thường nghỉ ăn trưa ở Quy Nhơn, và cuối chặng có thể ghé phố cổ Hội An ngay gần Đà Nẵng. Tuyến hợp với gia đình, nhóm bạn đi xuyên Việt và khách muốn ngắm biển miền Trung thay vì bay.",
            "Nha Trang to Da Nang is a journey up the central coast through Phu Yen, Binh Dinh and Quang Ngai. It is a long day, usually broken by lunch in Quy Nhon, and near the end you can detour to the old town of Hoi An just outside Da Nang. It suits families and groups touring Vietnam who prefer the coast to a flight.",
            "Нячанг – Дананг: путешествие вдоль побережья центрального Вьетнама через Фуйен, Биньдинь и Куангнгай. День долгий, обычно с обедом в Куинёне, а в конце можно заехать в старый город Хойан рядом с Данангом. Маршрут подходит семьям и компаниям, которые путешествуют по Вьетнаму и предпочитают побережье перелёту.",
        ),
        "stops": [
            ("Gành Đá Đĩa: bãi đá bazan độc đáo ở Phú Yên", "Ganh Da Dia: unique basalt columns in Phu Yen", "Ганьдадиа: уникальные базальтовые столбы в Фуйене"),
            ("Quy Nhơn: nghỉ trưa, ăn hải sản giữa chặng", "Quy Nhon: midway lunch break with seafood", "Куинён: обед с морепродуктами на полпути"),
            ("Phố cổ Hội An: ghé thêm trước khi vào Đà Nẵng", "Hoi An old town: an optional stop before Da Nang", "Старый город Хойан: заезд перед Данангом по желанию"),
        ],
        "tip": (
            "Nên xuất phát khoảng 5–6 giờ sáng, nếu muốn ghé Hội An hãy báo trước để tài xế tính thời gian hợp lý.",
            "Leave around 5–6 am, and if you want to stop in Hoi An let us know in advance so the driver can plan the timing.",
            "Выезжайте около 5–6 утра, а если хотите заехать в Хойан, предупредите заранее, чтобы водитель рассчитал время.",
        ),
    },
    "nt-cr": {
        "intro": (
            "Từ Nha Trang xuống khu nghỉ dưỡng Cam Ranh, xe chạy theo đại lộ Nguyễn Tất Thành ven biển tới dải resort Bãi Dài. Đây là chặng ngắn, đường rộng, một bên biển một bên núi. Khách chủ yếu là gia đình chuyển từ khách sạn trong phố ra resort, cặp đôi nghỉ dưỡng và khách đi ăn hải sản Cam Ranh.",
            "From Nha Trang to the Cam Ranh resort area the car follows the coastal Nguyen Tat Thanh boulevard down to the resorts of Bai Dai. It is a short ride on a wide road with sea on one side and hills on the other. Most riders are families moving from a city hotel to a resort, couples on holiday and diners heading for Cam Ranh seafood.",
            "Из Нячанга в курортную зону Камрани машина едет по прибрежному проспекту Нгуен Тат Тхань к отелям пляжа Бай Зай. Дорога короткая и широкая: с одной стороны море, с другой холмы. Чаще всего это семьи, переезжающие из городского отеля на курорт, пары на отдыхе и любители морепродуктов Камрани.",
        ),
        "stops": [
            ("Đầm Thủy Triều: nhà hàng hải sản bên đầm", "Thuy Trieu lagoon: seafood restaurants by the water", "Лагуна Тхуйчиеу: рыбные рестораны у воды"),
            ("Bãi Dài: bãi biển cát trắng dài nhiều cây số", "Bai Dai: kilometres of white sand beach", "Пляж Бай Зай: километры белого песка"),
            ("Đảo Bình Ba: đảo tôm hùm, đi tàu từ Cam Ranh", "Binh Ba island: lobster island, by boat from Cam Ranh", "Остров Биньба: остров лобстеров, на лодке из Камрани"),
        ],
        "tip": (
            "Nếu muốn ra đảo Bình Ba, nên đi buổi sáng để kịp chuyến tàu và hỏi trước tình hình sóng gió.",
            "If you plan to visit Binh Ba island, go in the morning to catch a boat and check the sea conditions first.",
            "Если собираетесь на остров Биньба, езжайте утром, чтобы успеть на лодку, и заранее уточните погоду на море.",
        ),
    },
}
