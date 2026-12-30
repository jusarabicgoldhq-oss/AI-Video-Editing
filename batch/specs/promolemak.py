TITLE="Promo Lemak"
DESK=[(0,1461),(1080,1224)]
HOOK=dict(style='drop',at=.35,len=5.0,foot='pl_hook',lines=[('h1','KOLESTEROL<br>TU LEMAK KE?',0),('hs','Atau lemak tu…',2.24),('h2','<span style="font-size:138px;white-space:nowrap">KOLESTEROL?</span>',4.45)])
E=[
(0.04,8.87,"Assalamualaikum warahmatullahi wabarakatuh dan salam sejahtera dari Uncle Doni, Dietitian Otai Malaysia, untuk Komuniti Sihat DICCI."),
(11.62,16.97,"Kita akan berkongsi dengan anda semua tajuk yang lebih best minggu depan."),
(17.32,20.20,"Iaitu apa? Tajuk pasal lemak. Kita akan cerita pasal apa?"),
(20.51,25.38,"Apakah fungsi lemak itu semua? Jenis-jenis lemak itu,"),
(25.67,29.95,"bagaimana lemak tu dihadamkan, bagaimana lemak tu diserapkan,"),
(30.98,33.22,"bagaimana lemak tu disimpan."),
(33.64,37.50,"Dan ada orang selalu tanya, eh lemak sakit jantung?"),
(37.68,44.05,"Kolesterol, lemak tu kolesterol ke? Kolesterol tu lemak ke? Okey, tunggu Mak Ngah, Pak Ngah minggu depan, insya-Allah kita kongsikan."),
(44.36,50.71,"Jumpa lagi minggu depan. Assalamualaikum dan salam sejahtera dari Uncle Doni, Dietitian Otai Malaysia."),
]
ITEMS=[
('name','uncle@5',11.8),
('pill','Minggu depan: tajuk paling best!',11.8,'tajuk@18'),
('foot','pl_lemak','tajuk@18','kita@19',0),
('list','apakah@21','bagaimana@25.7','Semua pasal <span style="color:#d3202a">LEMAK</span>',[('1','Fungsi lemak','fungsi@22'),('2','Jenis-jenis lemak','jenis-jenis@24')]),
('foot','pl_cerna','bagaimana@25.7',29.9,0),
('pill','Cara dihadam &amp; diserap','bagaimana@25.7',29.9,'3'),
('foot','pl_perut',31.0,33.2,3),
('pill','Di mana lemak disimpan',31.0,33.2,'4'),
('foot','pj_arteri','sakit@37',('kolesterol@38',.35),0),
('side','Lemak =','Kolesterol?','mid',39.2,40.5),
('side','Kolesterol =','Lemak?','bad',40.6,41.9),
('pill','Tunggu minggu depan!','tunggu@42','jumpa@44.5'),
('name','uncle@48','end'),
]
