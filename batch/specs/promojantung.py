TITLE="Promo Jantung Sumbat"
DESK=[(0,1404),(1080,1263)]
HOOK=dict(at=.35,len=4.5,foot='pj_hook',lines=[('h1','JANTUNG<br>SUMBAT…',0),('hs','betul ke sebab makanan',1.84),('h2','BERLEMAK<br>JE?',3.5)])
E=[
(0.04,8.89,"Assalamualaikum warahmatullahi wabarakatuh dan salam sejahtera dari Uncle Doni, Dietitian Otot Malaysia, untuk Komuniti Sihat DICCI."),
(10.27,13.16,"Ramai orang ada masalah jantung sumbat, kan?"),
(17.10,19.93,"Banyak orang jantung sumbat, tapi"),
(20.26,21.29,"apa sebabnya?"),
(21.77,26.53,"Dari makanan ke? Makanan tu berlemak ke? Berkolesterol ke?"),
(26.92,32.98,"Jadi, bila kita nak tahu lebih lanjut, tunggu minggu depan. Uncle Doni akan kupas"),
(33.28,39.79,"tentang jenis-jenis lemak. Dan mana lemak-lemak yang bahaya, mana lemak-lemak yang sihat untuk kita."),
(40.18,46.24,"Supaya kita boleh jaga makanan kita dan jaga jantung kita. Jumpa lagi minggu depan."),
(46.57,49.62,"Dari Uncle Doni, Dietitian Otot Malaysia."),
]
ITEMS=[
('name','uncle@5','ramai@10.4'),
('pill','Jantung sumbat','ramai@10.4','banyak@17.2'),
('foot','pj_arteri','jantung@18.3','apa@20.3',0),
('side','Sebab','Apa?','bad','apa@20.3','dari@21.8'),
('foot','pj_goreng','makanan@24',"jadi@27",0),
('pill','Tunggu minggu depan!','tunggu@30.2',33.0),
('vs',('jenis-jenis@34',0),'supaya@40','Jenis-jenis lemak',('Bahaya','bad',['Lemak yang','kena elak'],'bahaya@37'),('Sihat','ok',['Lemak yang','baik untuk kita'],'sihat@39')),
('foot','pj_sihat','makanan@41.9','jumpa@45',0),
('name','uncle@46.8','end'),
]
