CREATE TABLE roles (
  id SERIAL PRIMARY KEY,
  code VARCHAR(50) UNIQUE NOT NULL,
  name VARCHAR(100) NOT NULL
);

CREATE TABLE users (
  id BIGSERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  full_name VARCHAR(150) NOT NULL,
  role_id INT NOT NULL REFERENCES roles(id),
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE assets (
  id BIGSERIAL PRIMARY KEY,
  serial_number VARCHAR(100) UNIQUE NOT NULL,
  model VARCHAR(100) NOT NULL,
  segment VARCHAR(30) NOT NULL CHECK (segment IN ('workshop','field_service','pmc'))
);

CREATE TABLE work_orders (
  id BIGSERIAL PRIMARY KEY,
  wo_number VARCHAR(30) UNIQUE NOT NULL,
  segment VARCHAR(30) NOT NULL,
  status VARCHAR(30) NOT NULL,
  customer_name VARCHAR(150) NOT NULL,
  asset_id BIGINT NOT NULL REFERENCES assets(id),
  supervisor_id BIGINT REFERENCES users(id),
  due_at TIMESTAMP,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE parts (
  id BIGSERIAL PRIMARY KEY,
  part_number VARCHAR(80) UNIQUE NOT NULL,
  description TEXT NOT NULL,
  on_hand_qty NUMERIC(12,2) NOT NULL DEFAULT 0,
  unit_cost_sar NUMERIC(12,2) NOT NULL DEFAULT 0
);

CREATE INDEX idx_work_orders_segment_status ON work_orders(segment, status);
CREATE INDEX idx_work_orders_due_at ON work_orders(due_at);
