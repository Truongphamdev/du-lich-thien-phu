"""Bài cẩm nang du lịch (vi, en, ru) cho trang /cam-nang. Sửa xong chạy python3 scripts/build.py."""

GUIDES = [
    # ------------------------------------------------------------------
    # 1. Sân bay Cam Ranh -> Nha Trang
    # ------------------------------------------------------------------
    {
        "slug": "cam-ranh-airport-to-nha-trang",
        "img": "img/p/sbcr-nhatrang.jpg",
        "date": "2026-12-14",
        "minutes": 4,
        "routes": ["cxr-nt", "cxr-dl"],
        "title": (
            "Từ sân bay Cam Ranh về Nha Trang: xe buýt, taxi, Grab hay xe riêng?",
            "Cam Ranh Airport to Nha Trang: Bus, Taxi, Grab or Private Car",
            "Из аэропорта Камрань в Нячанг: автобус, такси, Grab или трансфер",
        ),
        "desc": (
            "Sân bay Cam Ranh cách Nha Trang khoảng 35 km. So sánh xe buýt, taxi, Grab và xe riêng đón sân bay: ưu nhược điểm, thời gian, giá xe trọn gói.",
            "Cam Ranh Airport (CXR) is about 35 km from Nha Trang. Compare the shuttle bus, taxi, Grab and a private transfer: pros, cons, travel time and fixed prices.",
            "Аэропорт Камрань находится примерно в 35 км от Нячанга. Сравниваем автобус, такси, Grab и индивидуальный трансфер: плюсы, минусы, время в пути и цены.",
        ),
        "body": (
            # --- vi ---
            "<h2>Sân bay Cam Ranh cách Nha Trang bao xa?</h2>"
            "<p>Sân bay quốc tế Cam Ranh (CXR) nằm cách trung tâm Nha Trang khoảng 35 km về phía nam. Xe chạy theo đại lộ Nguyễn Tất Thành men biển, ngang qua khu Bãi Dài với nhiều resort, thường mất khoảng 45 phút. Nếu khách sạn của bạn ở phía bắc thành phố hoặc đường đông thì có thể lâu hơn một chút. Không có tàu hỏa ra sân bay, nên mọi lựa chọn đều là đi đường bộ.</p>"
            "<h2>Các cách di chuyển phổ biến</h2>"
            "<ul>"
            "<li><strong>Xe buýt sân bay.</strong> Rẻ nhất. Xe đón ngay trước nhà ga và chạy dọc đường biển Trần Phú. Nhược điểm là có thể phải chờ xe chạy, điểm dừng chưa chắc gần khách sạn, và chỗ để vali lớn khá hạn chế. Giờ chạy và giá vé có thể thay đổi, bạn nên kiểm tra lại vào ngày đi.</li>"
            "<li><strong>Taxi tính theo đồng hồ.</strong> Có sẵn ở bãi taxi ngoài sảnh đến, không cần đặt trước. Tuy vậy số tiền cuối cùng phụ thuộc đồng hồ, lộ trình và phí cầu đường nên khó biết trước chính xác. Bạn nên chọn hãng taxi quen thuộc và nhắc tài xế bật đồng hồ.</li>"
            "<li><strong>Ứng dụng gọi xe (Grab, Xanh SM).</strong> Biết giá trước khi xác nhận, rất tiện. Nhưng bạn cần có mạng ngay khi hạ cánh, điểm đón ở sân bay đôi khi khó tìm, và giá có thể tăng vào giờ cao điểm hoặc đêm khuya.</li>"
            "<li><strong>Xe riêng đặt trước.</strong> Giá cố định, tài xế đón ở sảnh đến và đưa bạn tới tận cửa khách sạn. Đắt hơn xe buýt, nhưng vì tính tiền theo xe chứ không theo người nên đi nhóm hoặc gia đình thì thường rất đáng.</li>"
            "</ul>"
            "<h2>Khi nào nên đặt xe trước?</h2>"
            "<p>Nhiều chuyến bay tới Cam Ranh, nhất là chuyến quốc tế, hạ cánh vào buổi tối muộn hoặc sau nửa đêm. Lúc đó xe buýt có thể đã nghỉ, hàng chờ taxi dài, còn điện thoại thì sắp hết pin. Đặt xe trước cũng là lựa chọn nhẹ nhàng khi bạn đi cùng trẻ nhỏ, ông bà, mang túi golf hay nhiều vali lớn: bạn biết chắc xe đủ chỗ trước khi xuống máy bay.</p>"
            "<p>Chuyến bay trễ giờ là chuyện thường gặp. Bạn chỉ cần gửi số hiệu chuyến bay khi đặt, nếu máy bay đến muộn thì tài xế của Thiên Phú vẫn chờ bạn.</p>"
            "<h2>Bảng giá xe Thiên Phú Travel: sân bay Cam Ranh – Nha Trang</h2>"
            "<p>Giá một chiều, tính trọn gói cho cả xe, đã gồm xăng, phí cầu đường và tài xế:</p>"
            "<ul>"
            "<li><strong>Xe 4 chỗ:</strong> 400.000đ</li>"
            "<li><strong>Xe 7 chỗ:</strong> 450.000đ</li>"
            "<li><strong>Xe 16 chỗ:</strong> 900.000đ</li>"
            "<li><strong>Limousine 9 chỗ:</strong> 1.200.000đ</li>"
            "</ul>"
            "<p>Muốn lên thẳng Đà Lạt ngay khi xuống máy bay? Thiên Phú cũng chạy tuyến sân bay Cam Ranh – Đà Lạt, bạn không cần ghé Nha Trang trước.</p>"
            "<h2>Vài mẹo nhỏ khi đến nơi</h2>"
            "<ul>"
            "<li>Ở sảnh đến thường có quầy bán SIM và đổi tiền, nhưng tỷ giá ở sân bay hay kém hơn trong thành phố.</li>"
            "<li>Nên mang sẵn một ít tiền mặt VND cho những khoản nhỏ.</li>"
            "<li>Lưu sẵn địa chỉ khách sạn bằng tiếng Việt trong điện thoại để đưa cho tài xế.</li>"
            "</ul>"
            "<p>Bạn muốn đặt xe đón sân bay? Hãy gửi số hiệu chuyến bay, giờ đến, địa chỉ khách sạn và số người qua form đặt xe, Zalo hoặc WhatsApp số +84 964 559 794. Thiên Phú sẽ xác nhận lại đầy đủ bằng tin nhắn.</p>",
            # --- en ---
            "<h2>How far is Cam Ranh Airport from Nha Trang?</h2>"
            "<p>Cam Ranh International Airport (CXR) lies about 35 km south of central Nha Trang. The drive follows the Nguyen Tat Thanh coastal road past the beaches and resorts of the Bai Dai area and usually takes around 45 minutes, a little longer in heavy traffic or if your hotel is in the north of the city. There is no rail link to the airport, so every option goes by road.</p>"
            "<h2>Your options at a glance</h2>"
            "<ul>"
            "<li><strong>Airport shuttle bus.</strong> The cheapest way into town. Buses leave from outside the terminal and run along the main beach road. The downsides: you may wait for departure, the stop may not be close to your hotel, and space for big suitcases is limited. Timetables and fares change, so check on the day.</li>"
            "<li><strong>Metered taxi.</strong> Available at the rank outside arrivals with no booking needed. The final fare depends on the meter, the route and any tolls, so you will not know the exact cost in advance. Choose a well-known taxi brand and make sure the meter is running.</li>"
            "<li><strong>Ride-hailing apps (Grab, Xanh SM).</strong> You see the price before you confirm, which many travellers like. But you need mobile data the moment you land, airport pickup points can be confusing, and prices can rise at busy times and late at night.</li>"
            "<li><strong>Private transfer.</strong> A car booked in advance at a fixed price. The driver meets you at arrivals and takes you to your hotel door. It costs more than the bus, but because you pay per vehicle, not per person, it is often good value for families and groups.</li>"
            "</ul>"
            "<h2>When a pre-booked car makes sense</h2>"
            "<p>Many flights into Cam Ranh, especially international ones, land late in the evening or after midnight. At that hour the shuttle may have stopped, the taxi queue can be long, and nobody wants to fight with an app on a nearly flat phone. A pre-booked car is also the easy choice if you travel with children, elderly parents, golf bags or several large suitcases: you know the vehicle will fit everything before you even land.</p>"
            "<p>Delays happen. Send us your flight number when you book, and if your flight is late, the driver waits for you.</p>"
            "<h2>Thien Phu Travel prices: Cam Ranh Airport to Nha Trang</h2>"
            "<p>One-way prices per vehicle, including fuel, tolls and the driver:</p>"
            "<ul>"
            "<li><strong>Sedan (up to 4 passengers):</strong> 400,000 VND</li>"
            "<li><strong>SUV (up to 7 passengers):</strong> 450,000 VND</li>"
            "<li><strong>Minibus (16 seats):</strong> 900,000 VND</li>"
            "<li><strong>Limousine (9 seats):</strong> 1,200,000 VND</li>"
            "</ul>"
            "<p>Heading straight to Da Lat? We also drive directly from Cam Ranh Airport to Da Lat, so there is no need to stop in Nha Trang first.</p>"
            "<h2>A few arrival tips</h2>"
            "<ul>"
            "<li>The arrivals hall usually has SIM card and currency exchange counters, though airport rates are often less favourable than in town.</li>"
            "<li>Carry some cash in Vietnamese dong for small expenses.</li>"
            "<li>Save your hotel address in Vietnamese on your phone to show the driver.</li>"
            "</ul>"
            "<p>Ready to book your airport pickup? Send your flight number, arrival time, hotel address and number of passengers via the booking form, WhatsApp or Zalo at +84 964 559 794, and we will confirm everything in writing.</p>",
            # --- ru ---
            "<h2>Сколько ехать из аэропорта Камрань до Нячанга?</h2>"
            "<p>Международный аэропорт Камрань (CXR) находится примерно в 35 км к югу от центра Нячанга. Дорога идёт по прибрежному шоссе Нгуен Тат Тхань мимо пляжей и отелей района Баи Зай и обычно занимает около 45 минут. Если отель на севере города или на дорогах пробки, путь может занять чуть больше. Поезда в аэропорт нет, так что все варианты автомобильные.</p>"
            "<h2>Какие есть варианты</h2>"
            "<ul>"
            "<li><strong>Автобус от аэропорта.</strong> Самый бюджетный способ. Автобусы отправляются от терминала и идут вдоль набережной. Минусы: иногда приходится ждать отправления, остановка может оказаться далеко от отеля, а места для больших чемоданов немного. Расписание и стоимость меняются, уточняйте в день поездки.</li>"
            "<li><strong>Такси по счётчику.</strong> Стоянка прямо у выхода из зоны прилёта, бронировать заранее не нужно. Но итоговая сумма зависит от счётчика, маршрута и платных участков, поэтому точную цену заранее не узнать. Выбирайте известные таксомоторные компании и следите, чтобы счётчик был включён.</li>"
            "<li><strong>Приложения такси (Grab, Xanh SM).</strong> Цена видна до подтверждения заказа, это удобно. Однако нужен мобильный интернет сразу после посадки, место встречи в аэропорту бывает непросто найти, а в часы пик и ночью цены часто растут.</li>"
            "<li><strong>Индивидуальный трансфер.</strong> Машина, заказанная заранее, по фиксированной цене. Водитель встречает в зоне прилёта и довозит до дверей отеля. Дороже автобуса, но цена указана за автомобиль, а не за человека, поэтому семье или компании это часто выгодно.</li>"
            "</ul>"
            "<h2>Когда стоит заказать машину заранее</h2>"
            "<p>Многие рейсы в Камрань, особенно из России и других стран, прилетают поздно вечером или ночью. В это время автобус может уже не ходить, очередь на такси бывает длинной, а разбираться с приложением на почти севшем телефоне не хочется никому. Заранее заказанная машина удобна и тем, кто летит с детьми, пожилыми родителями, клюшками для гольфа или несколькими большими чемоданами: вы ещё до вылета знаете, что всё поместится.</p>"
            "<p>Рейсы нередко задерживаются. Укажите номер рейса при бронировании, и если самолёт опоздает, водитель вас дождётся.</p>"
            "<h2>Цены Thien Phu Travel: аэропорт Камрань – Нячанг</h2>"
            "<p>Цена в одну сторону за весь автомобиль, бензин, платные дороги и водитель включены:</p>"
            "<ul>"
            "<li><strong>Седан (до 4 пассажиров):</strong> 400 000 ₫</li>"
            "<li><strong>Внедорожник (до 7 пассажиров):</strong> 450 000 ₫</li>"
            "<li><strong>Микроавтобус (16 мест):</strong> 900 000 ₫</li>"
            "<li><strong>Лимузин (9 мест):</strong> 1 200 000 ₫</li>"
            "</ul>"
            "<p>Хотите сразу из аэропорта поехать в Далат? Мы возим и напрямую из Камрани в Далат, заезжать в Нячанг не обязательно.</p>"
            "<h2>Полезные советы по прилёте</h2>"
            "<ul>"
            "<li>В зоне прилёта обычно есть стойки с SIM-картами и обмен валюты, но курс в аэропорту, как правило, хуже, чем в городе.</li>"
            "<li>Держите при себе немного наличных донгов на мелкие расходы.</li>"
            "<li>Сохраните адрес отеля на вьетнамском в телефоне, чтобы показать водителю.</li>"
            "</ul>"
            "<p>Хотите заказать встречу в аэропорту? Пришлите номер рейса, время прилёта, адрес отеля и количество пассажиров через форму на сайте, в WhatsApp или Zalo по номеру +84 964 559 794, и мы письменно подтвердим все детали.</p>",
        ),
    },
    # ------------------------------------------------------------------
    # 2. Nha Trang <-> Đà Lạt
    # ------------------------------------------------------------------
    {
        "slug": "nha-trang-to-da-lat-by-car",
        "img": "img/p/dalat-nhatrang.jpg",
        "date": "2026-12-14",
        "minutes": 4,
        "routes": ["dl-nt", "cxr-dl"],
        "title": (
            "Đi Nha Trang – Đà Lạt bằng xe riêng: đèo Khánh Lê, mẹo và giá xe",
            "Nha Trang to Da Lat by Private Car: Route, Tips and Prices",
            "Из Нячанга в Далат на машине: перевал Кханьле, советы и цены",
        ),
        "desc": (
            "Nha Trang – Đà Lạt khoảng 140–150 km, đi chừng 3,5 tiếng qua đèo Khánh Lê. Kinh nghiệm chống say xe, mùa mưa, điểm dừng chân và giá xe riêng.",
            "Nha Trang to Da Lat is about 140–150 km, roughly 3.5 hours over the Khanh Le pass. Tips on motion sickness, rainy season, stops and private car prices.",
            "Из Нячанга в Далат около 140–150 км, примерно 3,5 часа через перевал Кханьле. Советы при укачивании, сезон дождей, остановки и цены на трансфер.",
        ),
        "body": (
            # --- vi ---
            "<h2>Cung đường qua đèo Khánh Lê</h2>"
            "<p>Từ Nha Trang lên Đà Lạt dài khoảng 140–150 km, xe riêng thường đi mất chừng 3,5 tiếng. Đường chạy theo quốc lộ 27C, qua Khánh Vĩnh rồi leo đèo Khánh Lê, đoạn đèo dài và nhiều khúc cua, đi qua vùng Hòn Giao. Đây là cung đường ngắn nhất giữa biển và cao nguyên, cũng là một trong những đoạn đèo đẹp nhất miền Trung.</p>"
            "<h2>Trên đường có gì?</h2>"
            "<ul>"
            "<li><strong>Cảnh đẹp.</strong> Rừng thông, núi xanh, mây lững lờ và những thung lũng sâu. Ngày nắng đẹp nhìn rất xa, đôi khi xe chạy xuyên qua mây.</li>"
            "<li><strong>Khí hậu khác hẳn.</strong> Đà Lạt ở độ cao khoảng 1.500 m nên mát hơn Nha Trang rất nhiều, sáng sớm và buổi tối khá lạnh. Nhớ mang theo áo khoác, kể cả khi ở Nha Trang đang nắng nóng.</li>"
            "<li><strong>Đèo nhiều cua.</strong> Người dễ say xe nên uống thuốc chống say khoảng 30–60 phút trước khi đi, ăn nhẹ, ngồi ghế trước, nhìn về phía xa thay vì nhìn điện thoại, và mở hé cửa kính khi cần. Cứ báo tài xế nếu muốn dừng nghỉ.</li>"
            "<li><strong>Đường đèo cần tay lái quen.</strong> Đường đã trải nhựa nhưng có đoạn hẹp, dốc, vực sâu và thường gặp xe tải, xe khách. Một tài xế địa phương quen đèo sẽ giúp chuyến đi an toàn và nhẹ nhàng hơn nhiều.</li>"
            "</ul>"
            "<h2>Nên đi lúc nào?</h2>"
            "<p>Tốt nhất là đi ban ngày, khởi hành buổi sáng để qua đèo khi trời còn sáng rõ, vừa an toàn vừa ngắm được cảnh. Chiều muộn trên đèo hay có sương mù.</p>"
            "<p>Mùa mưa ở miền Trung thường rơi vào khoảng tháng 9 đến tháng 12. Những đợt mưa lớn có thể gây sạt lở trên đèo, có lúc đường bị hạn chế lưu thông. Nếu đi vào mùa này, hãy theo dõi thời tiết và hỏi Thiên Phú về tình trạng đường trước ngày đi. Khi cần, có thể đi đường vòng khác dài hơn.</p>"
            "<h2>Những chỗ đáng dừng chân</h2>"
            "<ul>"
            "<li>Các điểm ngắm cảnh trên đèo Khánh Lê để chụp ảnh núi rừng và mây.</li>"
            "<li>Quán cà phê, quán nước ven đường dọc đèo để nghỉ chân.</li>"
            "<li>Khu vực Hòn Giao trên đỉnh, không khí đã bắt đầu se lạnh.</li>"
            "</ul>"
            "<p>Đi xe riêng thì bạn dừng ở đâu, bao lâu là tùy bạn. Cứ nói với tài xế.</p>"
            "<h2>Bảng giá xe Thiên Phú Travel: Nha Trang – Đà Lạt</h2>"
            "<p>Giá một chiều trọn gói cho cả xe, áp dụng cả chiều Đà Lạt về Nha Trang:</p>"
            "<ul>"
            "<li><strong>Xe 4 chỗ:</strong> 900.000đ</li>"
            "<li><strong>Xe 7 chỗ:</strong> 1.000.000đ</li>"
            "<li><strong>Xe 16 chỗ:</strong> 2.000.000đ</li>"
            "<li><strong>Limousine 9 chỗ:</strong> 2.400.000đ</li>"
            "</ul>"
            "<p>Vừa hạ cánh ở Cam Ranh? Thiên Phú có thể đón thẳng tại sân bay Cam Ranh và chở bạn lên Đà Lạt.</p>"
            "<p>Bạn muốn đặt xe đi Đà Lạt? Gửi ngày giờ đi, địa chỉ đón và số người qua form đặt xe, Zalo hoặc WhatsApp số +84 964 559 794, Thiên Phú sẽ báo lại ngay.</p>",
            # --- en ---
            "<h2>The route over the Khanh Le pass</h2>"
            "<p>The road from Nha Trang to Da Lat is about 140–150 km and takes around 3.5 hours by private car. It follows highway QL27C through Khanh Vinh and then climbs the Khanh Le pass, a long, winding mountain road through the Hon Giao area. It is the shortest way from the coast to the highlands and one of the most scenic drives in central Vietnam.</p>"
            "<h2>What to expect on the way</h2>"
            "<ul>"
            "<li><strong>Scenery.</strong> Pine forest, green mountains, drifting clouds and deep valleys. On a clear day the views go on for miles, and sometimes you drive right through the clouds.</li>"
            "<li><strong>A different climate.</strong> Da Lat sits at around 1,500 m, so it is much cooler than Nha Trang, with chilly mornings and evenings. Bring a jacket, even if it is hot on the beach when you leave.</li>"
            "<li><strong>Lots of bends.</strong> If you get carsick, take motion sickness tablets 30–60 minutes before departure, eat something light, sit in the front, look at the horizon rather than your phone, and let in some fresh air. Ask the driver to stop whenever you need a break.</li>"
            "<li><strong>A road for experienced drivers.</strong> The road is paved, but some stretches are narrow and steep, with sharp drops and plenty of trucks and buses. A local driver who knows the pass well makes the trip safer and far more relaxing.</li>"
            "</ul>"
            "<h2>When to travel</h2>"
            "<p>Travel in daylight if you can. A morning departure means you cross the pass with good visibility, which is safer and lets you enjoy the views. Fog is common on the pass later in the afternoon.</p>"
            "<p>The rainy season on the central coast usually runs from about September to December. Heavy rain can cause landslides on the pass, and the road is sometimes restricted. If you travel in these months, watch the forecast and ask us about road conditions before your trip. If needed, a longer alternative route is possible.</p>"
            "<h2>Stops worth making</h2>"
            "<ul>"
            "<li>Viewpoints along the Khanh Le pass for photos of the mountains and clouds.</li>"
            "<li>Roadside cafes and drink stops on the pass for a rest.</li>"
            "<li>The Hon Giao area near the top, where the air already turns cool.</li>"
            "</ul>"
            "<p>With a private car, you decide where to stop and for how long. Just tell the driver.</p>"
            "<h2>Thien Phu Travel prices: Nha Trang to Da Lat</h2>"
            "<p>One-way prices per vehicle, the same in the Da Lat to Nha Trang direction:</p>"
            "<ul>"
            "<li><strong>Sedan (up to 4 passengers):</strong> 900,000 VND</li>"
            "<li><strong>SUV (up to 7 passengers):</strong> 1,000,000 VND</li>"
            "<li><strong>Minibus (16 seats):</strong> 2,000,000 VND</li>"
            "<li><strong>Limousine (9 seats):</strong> 2,400,000 VND</li>"
            "</ul>"
            "<p>Just landed at Cam Ranh? We can pick you up at the airport and drive you straight to Da Lat.</p>"
            "<p>Want to book your ride to Da Lat? Send your date, time, pickup address and number of passengers via the booking form, WhatsApp or Zalo at +84 964 559 794, and we will get back to you quickly.</p>",
            # --- ru ---
            "<h2>Дорога через перевал Кханьле</h2>"
            "<p>Расстояние от Нячанга до Далата около 140–150 км, на машине дорога занимает примерно 3,5 часа. Маршрут идёт по трассе QL27C через Кханьвинь, а затем поднимается на перевал Кханьле: длинный серпантин через район Хонзяо. Это самый короткий путь от моря в горы и одна из самых живописных дорог центрального Вьетнама.</p>"
            "<h2>Чего ждать в пути</h2>"
            "<ul>"
            "<li><strong>Виды.</strong> Сосновые леса, зелёные горы, облака и глубокие долины. В ясную погоду видно очень далеко, а иногда машина проезжает прямо сквозь облака.</li>"
            "<li><strong>Другой климат.</strong> Далат расположен на высоте около 1500 м, поэтому там заметно прохладнее, чем в Нячанге, особенно утром и вечером. Возьмите куртку, даже если у моря жарко.</li>"
            "<li><strong>Много поворотов.</strong> Если вас укачивает, примите таблетку от укачивания за 30–60 минут до выезда, плотно не ешьте, садитесь вперёд, смотрите на горизонт, а не в телефон, и приоткрывайте окно. Попросите водителя остановиться, когда понадобится передышка.</li>"
            "<li><strong>Дорога для опытного водителя.</strong> Покрытие асфальтовое, но местами дорога узкая и крутая, с обрывами и большим количеством грузовиков и автобусов. Местный водитель, который хорошо знает перевал, делает поездку безопаснее и спокойнее.</li>"
            "</ul>"
            "<h2>Когда лучше ехать</h2>"
            "<p>Лучше ехать днём. Если выехать утром, перевал вы проедете при хорошей видимости: так безопаснее, и виды гораздо лучше. Ближе к вечеру на перевале часто бывает туман.</p>"
            "<p>Сезон дождей на центральном побережье обычно длится примерно с сентября по декабрь. Сильные ливни могут вызывать оползни на перевале, иногда движение ограничивают. Если едете в эти месяцы, следите за прогнозом и спросите нас о состоянии дороги перед поездкой. При необходимости можно поехать более длинным объездным маршрутом.</p>"
            "<h2>Где стоит остановиться</h2>"
            "<ul>"
            "<li>Смотровые площадки на перевале Кханьле, чтобы сфотографировать горы и облака.</li>"
            "<li>Придорожные кафе на перевале, где можно выпить кофе и отдохнуть.</li>"
            "<li>Район Хонзяо наверху, где уже чувствуется горная прохлада.</li>"
            "</ul>"
            "<p>На индивидуальной машине вы сами решаете, где и сколько стоять. Просто скажите водителю.</p>"
            "<h2>Цены Thien Phu Travel: Нячанг – Далат</h2>"
            "<p>Цена в одну сторону за весь автомобиль, в обратном направлении из Далата в Нячанг такая же:</p>"
            "<ul>"
            "<li><strong>Седан (до 4 пассажиров):</strong> 900 000 ₫</li>"
            "<li><strong>Внедорожник (до 7 пассажиров):</strong> 1 000 000 ₫</li>"
            "<li><strong>Микроавтобус (16 мест):</strong> 2 000 000 ₫</li>"
            "<li><strong>Лимузин (9 мест):</strong> 2 400 000 ₫</li>"
            "</ul>"
            "<p>Только что прилетели в Камрань? Мы можем встретить вас в аэропорту и отвезти сразу в Далат.</p>"
            "<p>Хотите заказать поездку в Далат? Напишите дату, время, адрес подачи и количество пассажиров через форму на сайте, в WhatsApp или Zalo по номеру +84 964 559 794, и мы быстро ответим.</p>",
        ),
    },
    # ------------------------------------------------------------------
    # 3. TP.HCM -> Mũi Né
    # ------------------------------------------------------------------
    {
        "slug": "ho-chi-minh-city-to-mui-ne",
        "img": "img/p/hcm-muine.jpg",
        "date": "2026-12-14",
        "minutes": 4,
        "routes": ["hcm-mn", "mn-dl"],
        "title": (
            "Từ Sài Gòn đi Mũi Né: xe khách, tàu hỏa hay xe riêng?",
            "Ho Chi Minh City to Mui Ne: Bus, Train or Private Car",
            "Из Хошимина в Муйне: автобус, поезд или индивидуальный трансфер",
        ),
        "desc": (
            "Sài Gòn – Mũi Né khoảng 200 km, nay chỉ mất 3–3,5 tiếng nhờ cao tốc Dầu Giây – Phan Thiết. So sánh xe khách, tàu, xe riêng và gợi ý điểm tham quan.",
            "Saigon to Mui Ne is about 200 km, now around 3–3.5 hours via the new expressway. Compare bus, train and private car, plus what to see in Mui Ne.",
            "Из Хошимина (Сайгона) в Муйне около 200 км, по новой скоростной трассе 3–3,5 часа. Сравниваем автобус, поезд и трансфер, плюс что посмотреть.",
        ),
        "body": (
            # --- vi ---
            "<h2>Sài Gòn đi Mũi Né bao lâu?</h2>"
            "<p>Mũi Né thuộc Phan Thiết, cách trung tâm Sài Gòn khoảng 200 km. Từ khi có cao tốc Dầu Giây – Phan Thiết, xe riêng thường chỉ mất khoảng 3–3,5 tiếng, tùy giờ ra khỏi thành phố và tình hình giao thông. Trước đây đi quốc lộ 1 mất lâu hơn nhiều, nên Mũi Né giờ đã đủ gần cho một chuyến đi cuối tuần.</p>"
            "<h2>Các cách di chuyển</h2>"
            "<ul>"
            "<li><strong>Xe khách giường nằm hoặc limousine.</strong> Rẻ, nhiều chuyến mỗi ngày. Tuy nhiên bạn phải ra văn phòng hoặc bến xe đúng giờ, xe có thể dừng đón trả khách dọc đường, và điểm trả chưa chắc ngay khách sạn.</li>"
            "<li><strong>Tàu hỏa đến Phan Thiết.</strong> Thoải mái, không lo kẹt xe. Nhưng ga Phan Thiết vẫn cách Mũi Né một đoạn, bạn cần thêm taxi hoặc xe để về resort. Lịch tàu có thể thay đổi, nên kiểm tra trước.</li>"
            "<li><strong>Xe riêng.</strong> Đón tận nhà hoặc khách sạn ở Sài Gòn, trả tận cửa resort ở Mũi Né, giờ đi do bạn chọn, dừng nghỉ khi cần. Tính tiền theo xe nên đi gia đình, nhóm bạn thì rất hợp lý.</li>"
            "</ul>"
            "<h2>Mũi Né có gì chơi?</h2>"
            "<ul>"
            "<li><strong>Đồi cát đỏ (đồi cát bay).</strong> Gần khu resort, đẹp nhất lúc hoàng hôn khi cát chuyển sang màu đỏ cam.</li>"
            "<li><strong>Đồi cát trắng (Bàu Trắng).</strong> Xa hơn về phía đông bắc, khoảng một tiếng đi xe. Đồi cát rộng mênh mông bên cạnh hồ, nhiều người dậy thật sớm để ngắm bình minh ở đây. Bạn có thể thuê xe jeep hoặc xe địa hình để lên đồi.</li>"
            "<li><strong>Suối Tiên.</strong> Con suối nhỏ nước cạn, bạn đi chân trần ngược dòng giữa những vách cát đỏ trắng.</li>"
            "<li><strong>Làng chài Mũi Né.</strong> Buổi sáng sớm có thuyền thúng cập bến, cảnh mua bán hải sản rất nhộn nhịp.</li>"
            "</ul>"
            "<p>Đi xe riêng, bạn có thể ghé vài điểm này ngay trên đường đến resort, hoặc hẹn tài xế đưa đi trong một buổi.</p>"
            "<p>Buổi trưa cát rất nóng và nắng gắt, nên đi đồi cát vào sáng sớm hoặc chiều muộn, mang theo kem chống nắng, mũ và nước uống.</p>"
            "<h2>Bảng giá xe Thiên Phú Travel: Sài Gòn – Mũi Né</h2>"
            "<p>Giá một chiều trọn gói cho cả xe, đã gồm xăng, phí cao tốc và tài xế:</p>"
            "<ul>"
            "<li><strong>Xe 4 chỗ:</strong> 1.400.000đ</li>"
            "<li><strong>Xe 7 chỗ:</strong> 1.500.000đ</li>"
            "<li><strong>Xe 16 chỗ:</strong> 2.500.000đ</li>"
            "<li><strong>Limousine 9 chỗ:</strong> 3.000.000đ</li>"
            "</ul>"
            "<p>Sau Mũi Né muốn lên Đà Lạt? Thiên Phú cũng chạy tuyến Mũi Né – Đà Lạt, bạn có thể ghép thành một hành trình liền mạch.</p>"
            "<p>Bạn muốn đặt xe đi Mũi Né? Gửi ngày giờ, địa chỉ đón, tên resort và số người qua form đặt xe, Zalo hoặc WhatsApp số +84 964 559 794, Thiên Phú sẽ xác nhận ngay.</p>",
            # --- en ---
            "<h2>How long does it take from Saigon to Mui Ne?</h2>"
            "<p>Mui Ne, part of Phan Thiet, is about 200 km from central Ho Chi Minh City. Since the Dau Giay – Phan Thiet expressway opened, a private car usually takes around 3–3.5 hours, depending on when you leave the city and on traffic. The old route along Highway 1 took much longer, so Mui Ne is now an easy weekend escape.</p>"
            "<h2>Your options</h2>"
            "<ul>"
            "<li><strong>Sleeper or limousine bus.</strong> Cheap, with many departures a day. But you have to get to the bus office or station on time, buses may stop along the way to pick up and drop off, and the drop-off point is not always your hotel.</li>"
            "<li><strong>Train to Phan Thiet.</strong> Comfortable and free of traffic jams. However, Phan Thiet station is still some distance from Mui Ne, so you need a taxi or car for the last leg. Schedules can change, so check before you go.</li>"
            "<li><strong>Private car.</strong> Door to door from your home or hotel in Saigon to your resort in Mui Ne, leaving when you want and stopping when you need. You pay per vehicle, which works out well for families and groups.</li>"
            "</ul>"
            "<h2>What to see in Mui Ne</h2>"
            "<ul>"
            "<li><strong>Red sand dunes.</strong> Close to the resort strip and at their best at sunset, when the sand glows orange and red.</li>"
            "<li><strong>White sand dunes (Bau Trang).</strong> Further northeast, roughly an hour's drive. A vast sweep of sand next to a lake, and many visitors get up very early to watch the sunrise here. Jeeps and quad bikes can usually be rented on site.</li>"
            "<li><strong>Fairy Stream.</strong> A shallow stream you walk barefoot, wading upstream between red and white sand cliffs.</li>"
            "<li><strong>Mui Ne fishing village.</strong> Early in the morning, round basket boats come ashore and the beach turns into a busy seafood market.</li>"
            "</ul>"
            "<p>With a private car, you can see some of these on the way to your resort, or arrange a half-day trip with the driver.</p>"
            "<p>The dunes get very hot around midday, so go early in the morning or late in the afternoon, and bring sunscreen, a hat and plenty of water.</p>"
            "<h2>Thien Phu Travel prices: Saigon to Mui Ne</h2>"
            "<p>One-way prices per vehicle, including fuel, expressway tolls and the driver:</p>"
            "<ul>"
            "<li><strong>Sedan (up to 4 passengers):</strong> 1,400,000 VND</li>"
            "<li><strong>SUV (up to 7 passengers):</strong> 1,500,000 VND</li>"
            "<li><strong>Minibus (16 seats):</strong> 2,500,000 VND</li>"
            "<li><strong>Limousine (9 seats):</strong> 3,000,000 VND</li>"
            "</ul>"
            "<p>Going on to Da Lat after the beach? We also drive Mui Ne to Da Lat, so you can link the two into one smooth trip.</p>"
            "<p>Ready to book your ride to Mui Ne? Send your date, time, pickup address, resort name and number of passengers via the booking form, WhatsApp or Zalo at +84 964 559 794, and we will confirm right away.</p>",
            # --- ru ---
            "<h2>Сколько ехать из Сайгона в Муйне?</h2>"
            "<p>Муйне относится к городу Фантхьет и находится примерно в 200 км от центра Хошимина (Сайгона). С открытием скоростной трассы Дау Зай – Фантхьет дорога на машине обычно занимает около 3–3,5 часа, в зависимости от времени выезда из города и пробок. Раньше по старому шоссе №1 ехали намного дольше, а теперь Муйне вполне подходит даже для поездки на выходные.</p>"
            "<h2>Какие есть варианты</h2>"
            "<ul>"
            "<li><strong>Спальный автобус или лимузин-автобус.</strong> Недорого, рейсов много. Но нужно вовремя добраться до офиса или автовокзала, по пути автобус может останавливаться, а высаживают не всегда у вашего отеля.</li>"
            "<li><strong>Поезд до Фантхьета.</strong> Удобно и без пробок. Однако вокзал Фантхьета находится на некотором расстоянии от Муйне, так что до отеля придётся брать такси. Расписание меняется, уточняйте заранее.</li>"
            "<li><strong>Индивидуальный трансфер.</strong> От дома или отеля в Сайгоне прямо до дверей курорта в Муйне, выезд в удобное время, остановки по желанию. Цена за автомобиль, поэтому семьям и компаниям это выгодно.</li>"
            "</ul>"
            "<h2>Что посмотреть в Муйне</h2>"
            "<ul>"
            "<li><strong>Красные дюны.</strong> Рядом с курортной зоной, особенно красивы на закате, когда песок становится оранжево-красным.</li>"
            "<li><strong>Белые дюны (Бау Транг).</strong> Дальше на северо-восток, примерно час езды. Огромные песчаные холмы у озера, многие приезжают сюда очень рано, чтобы встретить рассвет. На месте обычно можно взять джип или квадроцикл.</li>"
            "<li><strong>Волшебный ручей (Суой Тиен).</strong> Неглубокий ручей, по которому идут босиком вверх по течению между красными и белыми песчаными скалами.</li>"
            "<li><strong>Рыбацкая деревня Муйне.</strong> Рано утром к берегу причаливают круглые лодки-корзины, и пляж превращается в шумный рыбный рынок.</li>"
            "</ul>"
            "<p>На своей машине часть этих мест можно посмотреть прямо по дороге к отелю или договориться с водителем о поездке на полдня.</p>"
            "<p>Днём песок сильно раскаляется, поэтому на дюны лучше ехать рано утром или ближе к вечеру и взять с собой солнцезащитный крем, головной убор и воду.</p>"
            "<h2>Цены Thien Phu Travel: Сайгон – Муйне</h2>"
            "<p>Цена в одну сторону за весь автомобиль, бензин, платная трасса и водитель включены:</p>"
            "<ul>"
            "<li><strong>Седан (до 4 пассажиров):</strong> 1 400 000 ₫</li>"
            "<li><strong>Внедорожник (до 7 пассажиров):</strong> 1 500 000 ₫</li>"
            "<li><strong>Микроавтобус (16 мест):</strong> 2 500 000 ₫</li>"
            "<li><strong>Лимузин (9 мест):</strong> 3 000 000 ₫</li>"
            "</ul>"
            "<p>После моря хотите в Далат? Мы возим и по маршруту Муйне – Далат, так что поездку легко объединить в одно путешествие.</p>"
            "<p>Хотите заказать трансфер в Муйне? Напишите дату, время, адрес подачи, название отеля и количество пассажиров через форму на сайте, в WhatsApp или Zalo по номеру +84 964 559 794, и мы сразу подтвердим заказ.</p>",
        ),
    },
    # ------------------------------------------------------------------
    # 4. Thuê xe riêng có tài xế ở Việt Nam
    # ------------------------------------------------------------------
    {
        "slug": "private-driver-vietnam-guide",
        "img": "img/p/g-interior.jpg",
        "date": "2026-12-14",
        "minutes": 5,
        "routes": ["cxr-nt", "hcm-dl", "dl-nt"],
        "title": (
            "Thuê xe riêng có tài xế ở Việt Nam: những điều cần biết",
            "Hiring a Private Car with Driver in Vietnam: What to Know",
            "Машина с водителем во Вьетнаме: что нужно знать",
        ),
        "desc": (
            "Thuê xe riêng có tài xế: giá gồm những gì, chọn xe 4, 7, 9 hay 16 chỗ, cách đặt xe, giá khứ hồi, thanh toán và những lưu ý để chuyến đi suôn sẻ.",
            "Hiring a car with driver in Vietnam: what the price includes, choosing a sedan, SUV, limousine or minibus, how to book, payment and tipping.",
            "Аренда машины с водителем во Вьетнаме: что входит в цену, как выбрать седан, внедорожник, лимузин или микроавтобус, как заказать и оплатить.",
        ),
        "body": (
            # --- vi ---
            "<h2>Giá xe đã gồm những gì?</h2>"
            "<p>Với Thiên Phú Travel, giá báo là giá trọn gói, bạn không phải trả thêm khoản nào trên đường:</p>"
            "<ul>"
            "<li>Xăng dầu và toàn bộ phí cầu đường, cao tốc.</li>"
            "<li>Tài xế suốt chặng đường.</li>"
            "<li>Nước uống và khăn lạnh miễn phí trên xe.</li>"
            "<li>Đón tận nơi và trả tận nơi: nhà riêng, khách sạn hay sân bay.</li>"
            "<li>Dừng nghỉ khi bạn cần: ăn uống, đi vệ sinh, chụp ảnh.</li>"
            "</ul>"
            "<p>Điều quan trọng: <strong>giá tính theo xe, không tính theo người</strong>. Xe 7 chỗ chở 2 người hay 6 người thì giá vẫn như nhau, nên đi càng đông càng tiết kiệm.</p>"
            "<h2>Chọn loại xe nào?</h2>"
            "<ul>"
            "<li><strong>Xe 4 chỗ (sedan):</strong> tối đa 4 khách, 2–3 vali.</li>"
            "<li><strong>Xe 7 chỗ (SUV):</strong> tối đa 7 khách, 4–5 vali.</li>"
            "<li><strong>Limousine 9 chỗ:</strong> 6–8 khách, ghế rộng êm, hợp đường dài.</li>"
            "<li><strong>Xe 16 chỗ:</strong> 10–15 khách, cho đoàn đông hoặc gia đình nhiều thế hệ.</li>"
            "</ul>"
            "<p>Hành lý thường là thứ quyết định. Nếu mang nhiều vali lớn, túi golf hay xe đẩy em bé, hãy chọn lớn hơn một cỡ cho thoải mái.</p>"
            "<h2>Đặt xe như thế nào?</h2>"
            "<p>Bạn chỉ cần gửi cho Thiên Phú:</p>"
            "<ol>"
            "<li>Ngày và giờ đón.</li>"
            "<li>Địa chỉ đón chính xác, hoặc số hiệu chuyến bay nếu đón sân bay.</li>"
            "<li>Điểm đến.</li>"
            "<li>Số người và số vali.</li>"
            "</ol>"
            "<p>Thiên Phú sẽ xác nhận lại mọi chi tiết bằng tin nhắn qua Zalo hoặc WhatsApp, để cả bạn lẫn tài xế đều nắm rõ. Đi khứ hồi thì giá bằng 2 lần giá một chiều. Đặt càng sớm, càng dễ có đúng loại xe bạn muốn.</p>"
            "<h2>Những điều nên biết thêm</h2>"
            "<ul>"
            "<li><strong>Ngôn ngữ.</strong> Phần lớn tài xế chỉ nói được ít tiếng Anh hoặc không nói được. Khách nước ngoài nên dùng ứng dụng dịch trên điện thoại. Mọi thông tin quan trọng đã được xác nhận bằng văn bản từ trước, nên bạn không cần lo.</li>"
            "<li><strong>Ghế trẻ em.</strong> Nếu cần, hãy hỏi trước khi đặt xe để Thiên Phú kiểm tra giúp.</li>"
            "<li><strong>Thanh toán.</strong> Thường trả tiền mặt bằng VND cho tài xế.</li>"
            "<li><strong>Tiền tip.</strong> Không bắt buộc, nhưng nếu hài lòng thì tài xế luôn rất vui khi nhận được.</li>"
            "</ul>"
            "<h2>Lên lịch trình nhiều chặng</h2>"
            "<p>Nếu bạn muốn đi nhiều nơi, chẳng hạn Sài Gòn, Mũi Né, Đà Lạt rồi Nha Trang, hãy gửi cả lịch trình một lần. Thiên Phú sẽ báo giá từng chặng để bạn dễ so sánh và chủ động sắp xếp ngày nghỉ ở mỗi nơi.</p>"
            "<p>Vào dịp cao điểm như Tết Nguyên đán, lễ 30/4 – 1/5 hay hè, nhu cầu thuê xe tăng mạnh, nên đặt sớm để chắc chắn có loại xe bạn cần.</p>"
            "<p>Bạn đã sẵn sàng cho chuyến đi? Gửi lịch trình qua form đặt xe, Zalo hoặc WhatsApp số +84 964 559 794, Thiên Phú sẽ báo giá và xác nhận ngay.</p>",
            # --- en ---
            "<h2>What is included in the price</h2>"
            "<p>With Thien Phu Travel, the price you are quoted is the price you pay, with nothing extra on the road:</p>"
            "<ul>"
            "<li>Fuel and all road and expressway tolls.</li>"
            "<li>Your driver for the whole journey.</li>"
            "<li>Free bottled water and cold towels in the car.</li>"
            "<li>Door-to-door pickup and drop-off: home, hotel or airport.</li>"
            "<li>Stops on request for food, toilets or photos.</li>"
            "</ul>"
            "<p>One key point: <strong>prices are per vehicle, not per person</strong>. An SUV costs the same with 2 passengers or 6, so the more of you share, the better the value.</p>"
            "<h2>Choosing the right vehicle</h2>"
            "<ul>"
            "<li><strong>Sedan:</strong> up to 4 passengers with 2–3 suitcases.</li>"
            "<li><strong>SUV:</strong> up to 7 passengers with 4–5 suitcases.</li>"
            "<li><strong>Limousine (9 seats):</strong> 6–8 passengers, with roomy, comfortable seats for long trips.</li>"
            "<li><strong>Minibus (16 seats):</strong> 10–15 passengers, for larger groups or big family trips.</li>"
            "</ul>"
            "<p>Luggage is usually what decides it. If you carry several large suitcases, golf bags or a stroller, go one size up and travel in comfort.</p>"
            "<h2>How to book</h2>"
            "<p>Just send us:</p>"
            "<ol>"
            "<li>The date and time of pickup.</li>"
            "<li>The exact pickup address, or your flight number for an airport pickup.</li>"
            "<li>Your destination.</li>"
            "<li>The number of passengers and pieces of luggage.</li>"
            "</ol>"
            "<p>We confirm every detail in writing via WhatsApp or Zalo, so you and the driver are on the same page. A round trip costs twice the one-way price. If anything changes, such as a new flight time or an extra passenger, just message us and we will update the booking.</p>"
            "<h2>Good to know</h2>"
            "<ul>"
            "<li><strong>Language.</strong> Most drivers speak only basic English, or none at all. A translation app on your phone helps a lot. The important details are already confirmed in writing before the trip, so there is little to explain on the day. Writing down your hotel name or address helps too.</li>"
            "<li><strong>Child seats.</strong> If you need one, ask us before you book and we will check what we can arrange.</li>"
            "<li><strong>Payment.</strong> Generally in cash, in Vietnamese dong, to the driver.</li>"
            "<li><strong>Tipping.</strong> Not required, but always appreciated if you are happy with the ride.</li>"
            "</ul>"
            "<h2>Planning a multi-stop trip</h2>"
            "<p>If you want to cover several places, say Saigon, Mui Ne, Da Lat and Nha Trang, send us the whole itinerary at once. We will quote each leg separately, so you can compare easily and decide how many nights to spend in each place. Having one point of contact for the whole journey also makes changes simpler if your plans shift along the way.</p>"
            "<p>During peak periods such as Tet (Lunar New Year), the late April to early May holidays and the summer months, demand for cars rises sharply. Book early to be sure of the vehicle size you need.</p>"
            "<p>Ready to plan your trip? Send your itinerary via the booking form, WhatsApp or Zalo at +84 964 559 794, and we will reply with a price and confirmation.</p>",
            # --- ru ---
            "<h2>Что входит в стоимость</h2>"
            "<p>У Thien Phu Travel названная цена окончательная, в дороге доплачивать ничего не нужно:</p>"
            "<ul>"
            "<li>Бензин и все платные дороги и скоростные трассы.</li>"
            "<li>Водитель на всём маршруте.</li>"
            "<li>Бесплатная питьевая вода и холодные влажные полотенца в машине.</li>"
            "<li>Подача и высадка от двери до двери: дом, отель или аэропорт.</li>"
            "<li>Остановки по вашей просьбе: перекусить, в туалет, сделать фото.</li>"
            "</ul>"
            "<p>Главное: <strong>цена указана за автомобиль, а не за человека</strong>. Внедорожник стоит одинаково, едут в нём двое или шестеро, поэтому чем больше компания, тем выгоднее.</p>"
            "<h2>Какую машину выбрать</h2>"
            "<ul>"
            "<li><strong>Седан:</strong> до 4 пассажиров и 2–3 чемодана.</li>"
            "<li><strong>Внедорожник:</strong> до 7 пассажиров и 4–5 чемоданов.</li>"
            "<li><strong>Лимузин (9 мест):</strong> 6–8 пассажиров, просторные удобные кресла для дальних поездок.</li>"
            "<li><strong>Микроавтобус (16 мест):</strong> 10–15 пассажиров, для больших компаний и семей.</li>"
            "</ul>"
            "<p>Обычно всё решает багаж. Если у вас несколько больших чемоданов, сумки для гольфа или детская коляска, лучше взять машину на размер больше.</p>"
            "<h2>Как заказать</h2>"
            "<p>Просто пришлите нам:</p>"
            "<ol>"
            "<li>Дату и время подачи.</li>"
            "<li>Точный адрес подачи или номер рейса, если нужна встреча в аэропорту.</li>"
            "<li>Пункт назначения.</li>"
            "<li>Количество пассажиров и чемоданов.</li>"
            "</ol>"
            "<p>Все детали мы подтверждаем письменно в WhatsApp или Zalo, чтобы и вы, и водитель точно знали план. Поездка туда и обратно стоит как две поездки в одну сторону. Если что-то изменится, например время рейса или число пассажиров, просто напишите нам, и мы обновим заказ.</p>"
            "<h2>Полезно знать</h2>"
            "<ul>"
            "<li><strong>Язык.</strong> Большинство водителей говорят по-английски совсем немного или не говорят вовсе, а русского, как правило, не знают. Выручит переводчик в телефоне. Всё важное согласовано письменно заранее, так что в день поездки объяснять почти ничего не придётся.</li>"
            "<li><strong>Детское кресло.</strong> Если нужно, спросите нас до бронирования, и мы проверим, что можно организовать.</li>"
            "<li><strong>Оплата.</strong> Как правило, наличными во вьетнамских донгах водителю.</li>"
            "<li><strong>Чаевые.</strong> Не обязательны, но если поездка понравилась, водитель будет рад.</li>"
            "</ul>"
            "<h2>Если маршрут из нескольких городов</h2>"
            "<p>Хотите посетить несколько мест, например Сайгон, Муйне, Далат и Нячанг? Пришлите сразу весь маршрут. Мы рассчитаем стоимость каждого отрезка отдельно, чтобы вам было удобно сравнить и решить, сколько дней провести в каждом городе. А если планы по ходу поездки изменятся, проще договориться с одним перевозчиком.</p>"
            "<p>В высокий сезон, например на Тет (вьетнамский Новый год), в праздники конца апреля и начала мая и летом, спрос на машины резко растёт. Бронируйте заранее, чтобы получить автомобиль нужного размера.</p>"
            "<p>Готовы спланировать поездку? Пришлите маршрут через форму на сайте, в WhatsApp или Zalo по номеру +84 964 559 794, и мы ответим с ценой и подтверждением.</p>",
        ),
    },
    # ------------------------------------------------------------------
    # 5. TP.HCM -> Đà Lạt
    # ------------------------------------------------------------------
    {
        "slug": "ho-chi-minh-city-to-da-lat",
        "img": "img/p/hcm-dalat.jpg",
        "date": "2026-12-14",
        "minutes": 4,
        "routes": ["hcm-dl", "mn-dl"],
        "title": (
            "Sài Gòn đi Đà Lạt: xe riêng, xe khách hay máy bay?",
            "Ho Chi Minh City to Da Lat: Car vs Bus vs Plane",
            "Из Хошимина в Далат: машина, автобус или самолёт?",
        ),
        "desc": (
            "Sài Gòn – Đà Lạt khoảng 300 km, 6–7 tiếng qua đèo Bảo Lộc. So sánh xe riêng, xe khách và máy bay, gợi ý điểm dừng chân và bảng giá xe riêng.",
            "Saigon to Da Lat is about 300 km, 6–7 hours via the Bao Loc pass. Compare private car, bus and plane, with stops worth making and private car prices.",
            "Из Хошимина (Сайгона) в Далат около 300 км, 6–7 часов через перевал Баолок. Сравниваем машину, автобус и самолёт, остановки в пути и цены.",
        ),
        "body": (
            # --- vi ---
            "<h2>Sài Gòn cách Đà Lạt bao xa?</h2>"
            "<p>Đà Lạt cách Sài Gòn khoảng 300 km. Đi đường bộ chủ yếu theo quốc lộ 20, qua Bảo Lộc rồi vượt đèo Bảo Lộc lên cao nguyên Lâm Đồng, thường mất khoảng 6–7 tiếng kể cả dừng nghỉ. Thời gian thực tế phụ thuộc giờ xuất phát, tình hình giao thông khi ra khỏi thành phố và số lần bạn dừng chân. Dọc đường, cảnh vật đổi dần từ đồng bằng nắng nóng sang núi đồi phủ thông, không khí cũng mát dần lên.</p>"
            "<h2>Xe riêng, xe khách hay máy bay?</h2>"
            "<ul>"
            "<li><strong>Máy bay.</strong> Bay chỉ khoảng 1 tiếng, nhưng cần cộng thêm thời gian ra sân bay, làm thủ tục, chờ lấy hành lý. Sân bay Liên Khương cách trung tâm Đà Lạt khoảng 30 km, nên vẫn cần thêm xe về thành phố. Cộng hết lại, đi máy bay thường vẫn mất khoảng 4 tiếng trở lên tính từ cửa nhà, và thời tiết vùng cao đôi khi làm chuyến bay bị trễ. Hợp với người đi một mình hoặc ít thời gian.</li>"
            "<li><strong>Xe khách giường nằm.</strong> Rẻ, nhiều chuyến cả ngày lẫn đêm. Đổi lại thời gian thường lâu hơn, phải ra bến hoặc văn phòng xe, và khó dừng ở nơi bạn muốn.</li>"
            "<li><strong>Xe riêng.</strong> Đón tận cửa, đi giờ nào tùy bạn, dừng ở đâu tùy bạn. Rất hợp cho gia đình có trẻ nhỏ, người lớn tuổi hoặc nhóm bạn, vì giá tính theo xe nên chia ra mỗi người không còn bao nhiêu.</li>"
            "</ul>"
            "<h2>Những điểm dừng chân trên đường</h2>"
            "<ul>"
            "<li><strong>Madagui.</strong> Khu du lịch rừng trên quốc lộ 20, nơi nghỉ chân quen thuộc giữa chặng.</li>"
            "<li><strong>Bảo Lộc.</strong> Nổi tiếng với những đồi chè xanh mướt. Ghé một quán trà hay đồi chè để thư giãn và chụp ảnh.</li>"
            "<li><strong>Khu vực thác Đambri.</strong> Gần Bảo Lộc, một trong những ngọn thác lớn của Lâm Đồng. Muốn ghé thì nên báo trước để sắp xếp thời gian. Nên mang giày bám tốt vì lối đi gần thác thường ẩm và trơn.</li>"
            "</ul>"
            "<p>Mẹo nhỏ: nên khởi hành sáng sớm để tránh kẹt xe ở Sài Gòn và qua đèo Bảo Lộc khi trời còn sáng. Lên tới Đà Lạt trời mát lạnh, nhất là buổi tối, nhớ mang áo khoác.</p>"
            "<h2>Bảng giá xe Thiên Phú Travel: Sài Gòn – Đà Lạt</h2>"
            "<p>Giá một chiều trọn gói cho cả xe, đã gồm xăng, phí cầu đường và tài xế:</p>"
            "<ul>"
            "<li><strong>Xe 4 chỗ:</strong> 2.400.000đ</li>"
            "<li><strong>Xe 7 chỗ:</strong> 2.500.000đ</li>"
            "<li><strong>Xe 16 chỗ:</strong> 4.500.000đ</li>"
            "<li><strong>Limousine 9 chỗ:</strong> 6.000.000đ</li>"
            "</ul>"
            "<p>Muốn ghé biển trước? Bạn có thể đi Sài Gòn – Mũi Né, nghỉ vài hôm rồi đi tiếp Mũi Né – Đà Lạt cùng Thiên Phú.</p>"
            "<p>Bạn muốn đặt xe đi Đà Lạt? Gửi ngày giờ, địa chỉ đón và số người qua form đặt xe, Zalo hoặc WhatsApp số +84 964 559 794, Thiên Phú sẽ xác nhận ngay.</p>",
            # --- en ---
            "<h2>How far is Da Lat from Saigon?</h2>"
            "<p>Da Lat is about 300 km from Ho Chi Minh City. By road you mostly follow Highway 20 through Bao Loc and up the Bao Loc pass onto the Lam Dong highlands. The drive usually takes around 6–7 hours including breaks; the exact time depends on when you leave, traffic getting out of the city and how often you stop. Along the way the landscape shifts from the hot, flat south to green hills and pine forest, and you will feel the air getting cooler as you climb.</p>"
            "<h2>Car, bus or plane?</h2>"
            "<ul>"
            "<li><strong>Plane.</strong> The flight itself is only about 1 hour, but add the trip to the airport, check-in and baggage claim. Lien Khuong airport is about 30 km from central Da Lat, so you still need a ride into town. Added up, flying often takes 4 hours or more door to door, and highland weather can sometimes delay flights. Best for solo travellers or anyone short on time.</li>"
            "<li><strong>Sleeper bus.</strong> Cheap, with departures throughout the day and night. In return, the journey is usually longer, you have to get to the bus station or office, and you cannot stop where you like.</li>"
            "<li><strong>Private car.</strong> Door-to-door pickup, your own departure time and stops wherever you want. It is the best fit for families with children, older travellers and groups, and because you pay per vehicle, the cost per person drops quickly.</li>"
            "</ul>"
            "<h2>Stops worth making on the way</h2>"
            "<ul>"
            "<li><strong>Madagui.</strong> A forest tourism area on Highway 20 and a popular halfway break.</li>"
            "<li><strong>Bao Loc.</strong> Famous for its rolling green tea plantations. Stop at a tea house or plantation to stretch your legs and take photos.</li>"
            "<li><strong>Damb'ri waterfall area.</strong> Near Bao Loc, one of the larger waterfalls in Lam Dong. If you want to visit, tell us in advance so we can plan the time. Wear shoes with good grip, as paths near the falls can be wet and slippery.</li>"
            "</ul>"
            "<p>A tip: leave early in the morning to beat the Saigon traffic and cross the Bao Loc pass in daylight. Da Lat is cool, especially in the evening, so pack a jacket.</p>"
            "<h2>Thien Phu Travel prices: Saigon to Da Lat</h2>"
            "<p>One-way prices per vehicle, including fuel, tolls and the driver:</p>"
            "<ul>"
            "<li><strong>Sedan (up to 4 passengers):</strong> 2,400,000 VND</li>"
            "<li><strong>SUV (up to 7 passengers):</strong> 2,500,000 VND</li>"
            "<li><strong>Minibus (16 seats):</strong> 4,500,000 VND</li>"
            "<li><strong>Limousine (9 seats):</strong> 6,000,000 VND</li>"
            "</ul>"
            "<p>Want some beach time first? Go Saigon to Mui Ne, stay a few days, then continue from Mui Ne to Da Lat with us.</p>"
            "<p>Ready to book your ride to Da Lat? Send your date, time, pickup address and number of passengers via the booking form, WhatsApp or Zalo at +84 964 559 794, and we will confirm right away.</p>",
            # --- ru ---
            "<h2>Сколько километров от Сайгона до Далата?</h2>"
            "<p>Далат находится примерно в 300 км от Хошимина (Сайгона). По дороге вы едете в основном по трассе №20 через город Баолок и поднимаетесь по перевалу Баолок на плато Ламдонг. Обычно путь занимает около 6–7 часов с остановками; точное время зависит от часа выезда, пробок на выезде из города и того, как часто вы останавливаетесь. По пути жаркая равнина постепенно сменяется зелёными холмами и сосновыми лесами, и с каждым километром подъёма становится прохладнее.</p>"
            "<h2>Машина, автобус или самолёт?</h2>"
            "<ul>"
            "<li><strong>Самолёт.</strong> Сам перелёт длится около часа, но к нему добавляются дорога в аэропорт, регистрация и получение багажа. Аэропорт Льенкхыонг находится примерно в 30 км от центра Далата, так что до города всё равно нужна машина. В сумме от двери до двери обычно выходит 4 часа и больше, а погода в горах иногда задерживает рейсы. Подходит тем, кто путешествует налегке или ограничен во времени.</li>"
            "<li><strong>Спальный автобус.</strong> Дёшево, рейсы и днём, и ночью. Но в пути обычно дольше, нужно добираться до автовокзала или офиса, и остановиться там, где хочется, не получится.</li>"
            "<li><strong>Индивидуальный трансфер.</strong> Подача к двери, выезд в удобное время и остановки где угодно. Лучший вариант для семей с детьми, пожилых путешественников и компаний, а поскольку цена за машину, на каждого выходит недорого.</li>"
            "</ul>"
            "<h2>Где остановиться по дороге</h2>"
            "<ul>"
            "<li><strong>Мадаги.</strong> Лесная туристическая зона на трассе №20, популярное место для отдыха на полпути.</li>"
            "<li><strong>Баолок.</strong> Знаменит зелёными чайными плантациями. Загляните в чайный домик или на плантацию, чтобы размяться и сделать фото.</li>"
            "<li><strong>Район водопада Дамбри.</strong> Недалеко от Баолока, один из крупных водопадов провинции Ламдонг. Если хотите заехать, предупредите заранее, чтобы мы заложили время. Наденьте обувь с хорошей подошвой: тропинки у водопада часто мокрые и скользкие.</li>"
            "</ul>"
            "<p>Совет: выезжайте рано утром, чтобы не попасть в пробки на выезде из Сайгона и проехать перевал Баолок засветло. В Далате прохладно, особенно вечером, так что возьмите тёплую кофту или куртку.</p>"
            "<h2>Цены Thien Phu Travel: Сайгон – Далат</h2>"
            "<p>Цена в одну сторону за весь автомобиль, бензин, платные дороги и водитель включены:</p>"
            "<ul>"
            "<li><strong>Седан (до 4 пассажиров):</strong> 2 400 000 ₫</li>"
            "<li><strong>Внедорожник (до 7 пассажиров):</strong> 2 500 000 ₫</li>"
            "<li><strong>Микроавтобус (16 мест):</strong> 4 500 000 ₫</li>"
            "<li><strong>Лимузин (9 мест):</strong> 6 000 000 ₫</li>"
            "</ul>"
            "<p>Хотите сначала к морю? Поезжайте из Сайгона в Муйне, отдохните несколько дней, а потом вместе с нами отправляйтесь из Муйне в Далат.</p>"
            "<p>Хотите заказать трансфер в Далат? Напишите дату, время, адрес подачи и количество пассажиров через форму на сайте, в WhatsApp или Zalo по номеру +84 964 559 794, и мы сразу подтвердим заказ.</p>",
        ),
    },
]
