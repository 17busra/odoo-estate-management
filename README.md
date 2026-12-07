# Odoo Emlak Yönetim Modülü (`estate`)

Gayrimenkul ilanlarını, mülk türlerini, etiketleri ve alıcı tekliflerini yönetmek amacıyla geliştirilmiş özel bir Odoo modülüdür. Odoo ORM mimarisi, Python ve XML görünümleri kullanılarak oluşturulmuştur.

## Özellikler

- **Mülk Yönetimi (`estate.property`):** Beklenen fiyat, satış fiyatı, yaşam alanı, oda sayısı, bahçe yönü ve uygunluk durumu gibi detaylarla gayrimenkul ilanları oluşturma, takip etme ve yönetme.
- **Teklif Süreci (`estate.property.offer`):** Potansiyel alıcılardan gelen teklifleri alma, kabul etme veya reddetme; otomatik durum güncellemeleri ve fiyat doğrulamaları.
- **Kategorizasyon (`estate.property.type` & `estate.property.tag`):** Mülkleri türlerine (ör. Müstakil Ev, Daire) ve renk kodlu etiketlere (ör. Rahat, Yenilenmiş) göre düzenleme.
- **Satış Temsilcisi Entegrasyonu (`res.users`):** Belirli satış temsilcilerine atanan mülkleri takip etmek için genişletilmiş kullanıcı görünümleri.
- **Güvenlik ve Erişim Kontrolü:** `ir.model.access.csv` üzerinden yapılandırılmış model erişim yetkileri.

## Proje Yapısı

```text
estate/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── estate_property.py
│   ├── estate_property_offer.py
│   ├── estate_property_tag.py
│   └── estate_property_type.py
├── security/
│   └── ir.model.access.csv
└── views/
    ├── estate_menus.xml
    ├── estate_property_offer_views.xml
    ├── estate_property_tag_views.xml
    ├── estate_property_type_views.xml
    ├── estate_property_views.xml
    └── res_users_views.xml
