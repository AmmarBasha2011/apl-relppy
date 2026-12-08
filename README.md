# مكتبة relppy للغة APL

مكتبة relppy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `relppy`.

## التثبيت

```
عمار مكتبة تحميل relppy
```

أو من داخل مشروعك:

```apl
استورد relppy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `relppy`، فلازم تكون متسطبة:

```
pip install relppy
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 38، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريلبي_بروتوكول_بروسيس_يو` | `relppy.protocol.process_io` | دالة |
| `ريلبي_بروتوكول_ميساج` | `relppy.protocol.Message` | دالة |
| `ريلبي_بروتوكول_ميساج_باك` | `relppy.protocol.Message.pack` | دالة |
| `ريلبي_بروتوكول_ميساج_ريكف` | `relppy.protocol.Message.recv` | دالة |
| `ريلبي_بروتوكول_ميساج_سيند` | `relppy.protocol.Message.send` | دالة |
| `ريلبي_بروتوكول_ميساج_سيند_اك` | `relppy.protocol.Message.sendAck` | دالة |
| `ريلبي_بروتوكول_ميساج_ونباك` | `relppy.protocol.Message.unpack` | دالة |
| `ريلبي_سجل_هاندلير_ريلب_هاندلير` | `relppy.log_handler.RelpHandler` | دالة |
| `ريلبي_سجل_هاندلير_ريلب_هاندلير_أغلق` | `relppy.log_handler.RelpHandler.close` | دالة |
| `ريلبي_سجل_هاندلير_ريلب_هاندلير_إنشاء_سوكيت` | `relppy.log_handler.RelpHandler.createSocket` | دالة |
| `ريلبي_سجل_هاندلير_ريلب_هاندلير_يميت` | `relppy.log_handler.RelpHandler.emit` | دالة |
| `ريلبي_سيرفير_ريلب_تدفق_هاندلير` | `relppy.server.RelpStreamHandler` | دالة |
| `ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_أغلق` | `relppy.server.RelpStreamHandler.do_close` | دالة |
| `ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_أي` | `relppy.server.RelpStreamHandler.do_any` | دالة |
| `ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_افتح` | `relppy.server.RelpStreamHandler.do_open` | دالة |
| `ريلبي_سيرفير_ريلب_تدفق_هاندلير_دو_سيسلوج` | `relppy.server.RelpStreamHandler.do_syslog` | دالة |
| `ريلبي_سيرفير_ريلب_تدفق_هاندلير_فينيش` | `relppy.server.RelpStreamHandler.finish` | دالة |
| `ريلبي_سيرفير_ريلب_تدفق_هاندلير_هاندل` | `relppy.server.RelpStreamHandler.handle` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت` | `relppy.client.RelpTCPClient` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_أغلق` | `relppy.client.RelpTCPClient.close` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_إنشاء_كونيكتيون` | `relppy.client.RelpTCPClient.create_connection` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_اكير` | `relppy.client.RelpTCPClient.acker` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_تري_ريسيند` | `relppy.client.RelpTCPClient.try_resend` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_ريسيند` | `relppy.client.RelpTCPClient.resend` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_ريلب_نيجو` | `relppy.client.RelpTCPClient.relp_nego` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_سيند_كوماند` | `relppy.client.RelpTCPClient.send_command` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_سيندير` | `relppy.client.RelpTCPClient.sender` | دالة |
| `ريلبي_كلينت_ريلب_TCP_كلينت_سيندير_سيند` | `relppy.client.RelpTCPClient.sender_send` | دالة |
| `ريلبي_كلينت_ريلب_تلس_كلينت` | `relppy.client.RelpTlsClient` | دالة |
| `ريلبي_كلينت_ريلب_تلس_كلينت_إنشاء_كونيكتيون` | `relppy.client.RelpTlsClient.create_connection` | دالة |
| `ريلبي_كلينت_ريلب_ونيكس_كلينت` | `relppy.client.RelpUnixClient` | دالة |
| `ريلبي_كلينت_ريلب_ونيكس_كلينت_إنشاء_كونيكتيون` | `relppy.client.RelpUnixClient.create_connection` | دالة |
| `ريلبي_مين_تلسكلينت_خيار` | `relppy.main.tlsclient_option` | دالة |
| `ريلبي_مين_تلسيرفير_خيار` | `relppy.main.tlsserver_option` | دالة |
| `ريلبي_مين_فيربوس_خيار` | `relppy.main.verbose_option` | دالة |
| `ريلبي_مين_لوجير_تلس_خيارات` | `relppy.main.logger_tls_options` | دالة |
| `ريلبي_مين_هوستبورت_خيار` | `relppy.main.hostport_option` | دالة |
| `ريلبي_مين_ينكودينج_خيار` | `relppy.main.encoding_option` | دالة |
| `ريلبي_بروتوكول_بوفسيز` | `relppy.protocol.BUFSIZE` | ثابت |
| `ريلبي_بروتوكول_فيرسيون` | `relppy.protocol.VERSION` | ثابت |
| `ريلبي_فيرسيون_فيرسيون` | `relppy.version.VERSION` | ثابت |
| `ريلبي_كلينت_ريلب_TCP_كلينت_MAX_TXNR` | `relppy.client.RelpTCPClient.MAX_TXNR` | ثابت |
| `ريلبي_مين_فيرسيون` | `relppy.main.VERSION` | ثابت |
