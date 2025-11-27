# LeadRouter — Мини-CRM для распределения лидов

# 🗂 Модель данных

### **Operator**
- id  
- name  
- is_active (bool)  
- load_limit (int)  

### **Lead**
- id  
- external_id  

### **Source**
- id  
- name  

### **OperatorSourceWeight**
- operator_id  
- source_id  
- weight  

### **Contact**
- id  
- lead_id  
- operator_id (nullable)  
- source_id  

---

# Установка зависимостей

```
pip install -r requirements.txt
```

---

# Запуск приложения

```
uvicorn main:app --reload
```

Дополнительно:

```
uvicorn main:app --host 0.0.0.0 --port 8000
```

---

# Запуск в Docker

## 1. Собрать образ
```
docker build -t leadrouter .
```

## 2. Запустить контейнер
```
docker run -p 8000:8000 leadrouter
```

Теперь сервис доступен по адресу:
```
http://localhost:8000
```

