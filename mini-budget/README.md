# mini-budget Projesi

**Yazar:** Yiğit Bilge (251478059)
**Versiyon:** V1

## V1 Görev Listesi
1. 'list' komutunu while döngüsü kullanarak implemente et.
2. ledger.dat dosyası boşsa "No transactions found." uyarısı ver.
3. Çıktı formatını güzelleştir: '|' karakterlerini ' - ' ile değiştir (replace).

## V0 -> V1 Değişiklik Özeti
V0 sürümünde uygulamanın sadece temel iskeleti (`init`) ve dosyaya veri yazma işlemi (`add`) aktifti. Ancak verileri okuyup kullanıcıya gösterme özelliği yoktu. 

V1 aşamasında uygulamaya `while` döngüsü entegre edildi. Artık `list` komutu çağrıldığında sistem `.minibudget/ledger.dat` dosyasını açıyor, içerideki kayıtları döngü yardımıyla satır satır okuyor ve ekrana yazdırıyor. Formatlama yaparken henüz listeler (`[]`) öğrenilmediği için `replace()` metodu kullanılarak dik çizgiler (`|`) okunabilir tirelere çevrildi. Dosya boşsa kullanıcıya SPEC'te belirtildiği gibi uyarı verilmesi sağlandı.