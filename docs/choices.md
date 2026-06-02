# Engineering Choices and Trade-offs

## 1. Why YOLOv8?

Choice:
YOLOv8 Nano

Reason:

- Fast inference
- Easy tracking support
- Suitable for real-time CCTV analytics
- Lightweight deployment

Trade-off:

- Lower accuracy than larger YOLO models
- Faster execution preferred for challenge constraints

---

## 2. Why Virtual Line Crossing?

Choice:

A horizontal line is used for entry/exit counting.

Reason:

- Simple implementation
- Robust for entrance cameras
- Low computational overhead

Trade-off:

- May not handle complex entrances perfectly
- Good enough for MVP analytics

---

## 3. Why Event-Based Architecture?

Choice:

Detection layer generates structured events.

Reason:

- Decouples detection and analytics
- Easier scaling
- Cleaner architecture

Trade-off:

- Additional API layer required
- Better maintainability

---

## 4. Why FastAPI?

Choice:

FastAPI for analytics service.

Reason:

- High performance
- Automatic Swagger documentation
- Simple REST API development

Trade-off:

- Smaller ecosystem than Django
- Faster development speed

---

## 5. Why SQLite?

Choice:

SQLite database

Reason:

- Zero setup
- Lightweight
- Perfect for challenge scope

Trade-off:

- Not ideal for very large scale systems
- Sufficient for prototype and evaluation

---

## 6. Why Docker?

Choice:

Containerized deployment

Reason:

- Reproducibility
- Easy evaluation
- Consistent environment

Trade-off:

- Slightly larger setup size
- Required by challenge

---

## 7. Assumptions

- Camera position remains fixed
- Entry line is manually configured
- Tracking IDs remain stable
- Single-store deployment
- Events arrive in chronological order

---

## Future Improvements

- Multi-camera fusion
- Re-identification across cameras
- Kafka event streaming
- PostgreSQL backend
- Advanced anomaly detection
- POS transaction correlation
- Zone-level occupancy tracking
