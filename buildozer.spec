[app]
title = Servico do Sistema
package.name = servicosistema
package.domain = com.android.sys
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0

requirements = python3,kivy,requests,pyjnius,urllib3

android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, WAKE_LOCK, SYSTEM_ALERT_WINDOW

android.wakelock = True
android.entrypoint = org.kivy.android.PythonActivity