
CREATE TABLE IF NOT EXISTS work_orders (
    WorkOrderID VARCHAR(20) PRIMARY KEY,
    DateOpened DATE,
    Branch VARCHAR(100),
    Customer VARCHAR(150),
    Technician VARCHAR(150),
    EquipmentType VARCHAR(100),
    Priority VARCHAR(20),
    Status VARCHAR(30),
    HoursWorked NUMERIC(6,2),
    CompletionDate DATE
);
