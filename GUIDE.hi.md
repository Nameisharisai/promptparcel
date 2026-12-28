# PromptParcel का पहला इस्तेमाल

Python 3.10 या नया संस्करण चाहिए। [ZIP डाउनलोड करें](https://github.com/aashmitmishra6-stack/promptparcel/archive/refs/heads/main.zip) और उसे खोलें। जिस फ़ोल्डर में `promptparcel.py` है, वहाँ टर्मिनल खोलें।

### 1. पहले फ़ाइल का आकार देखें

```sh
python promptparcel.py --preview examples/price.py
```

इससे फ़ाइल का नाम और बाइट में आकार दिखेगा। अगर Windows पर `python` नहीं चलता तो `py` आज़माएँ।

### 2. सिर्फ़ ज़रूरी पंक्तियाँ चुनें

```sh
python promptparcel.py --lines 3:5 --number examples/price.py
```

इसमें पंक्ति 3 से 5 तक का कोड मूल पंक्ति संख्याओं के साथ दिखेगा। पूरी फ़ाइल में संभावित पासवर्ड मिलने पर कमांड रुक जाएगी।

### 3. कोड और टेस्ट को एक साथ सहेजें

```sh
python promptparcel.py -o parcel.md examples/price.py examples/test_price.py
```

अगर `parcel.md` पहले से है तो नया नाम दें। किसी भी AI सेवा में भेजने से पहले फ़ाइल खुद पढ़ें। फ़िल्टर कुछ निजी जानकारी छोड़ सकता है।

[समस्या बताएँ](https://github.com/aashmitmishra6-stack/promptparcel/issues/new/choose) या [योगदान का तरीका देखें](CONTRIBUTING.md)। किसी सार्वजनिक रिपोर्ट में निजी फ़ाइलें या असली पासवर्ड न डालें।
