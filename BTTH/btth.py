"""
PHẦN 1: BÁO CÁO PHÂN TÍCH THIẾT KẾ QUAN HỆ & VỊ TRÍ KHÓA NGOẠI


1. BẢNG XÁC ĐỊNH LOẠI QUAN HỆ:
   - Fleet – Driver : Quan hệ 1-N (Một đội xe có nhiều tài xế, một tài xế chỉ thuộc một đội)
   - Driver – Car   : Quan hệ N-N (Một tài xế lái nhiều xe, một xe có thể được lái bởi nhiều tài xế)

2. GIẢI THÍCH THIẾT KẾ:
   - Câu hỏi 1: Khóa ngoại (ForeignKey) liên kết Driver và Fleet đặt ở đâu? Tại sao?
     -> Trả lời: Bắt buộc đặt ở bảng 'drivers' (trường 'fleet_id').
     -> Lý do: Trong quan hệ 1-N, khóa ngoại luôn đặt ở bảng Nhiều (bảng con - Child Table).
        Một tài xế chỉ có thể thuộc tối đa 1 đội xe tại một thời điểm, việc đặt 'fleet_id' 
        ở đây giúp đảm bảo tính toàn vẹn dữ liệu và dễ dàng quản lý.

   - Câu hỏi 2: Quan hệ N-N giữa Driver và Car cấu hình gián tiếp qua bảng nào?
     -> Trả lời: Cấu hình gián tiếp qua bảng trung gian 'bookings'.
     -> Cơ chế: SQLAlchemy ORM sử dụng tham số `secondary="bookings"` để tự động thực hiện
        các câu lệnh JOIN phức tạp phía sau hậu trường, giúp lập trình viên truy xuất trực tiếp
        danh sách xe của tài xế qua `.cars` và ngược lại qua `.drivers`.

"""

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Fleet(Base):
    __tablename__ = "fleets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    # Quan hệ 1-N: Một Đội xe (Fleet) có nhiều Tài xế (Drivers)
    drivers = relationship("Driver", back_populates="fleet")


class Driver(Base):
    __tablename__ = "drivers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20), default="ACTIVE")
    
    fleet_id = Column(Integer, ForeignKey("fleets.id", ondelete="SET NULL"), nullable=True)

    fleet = relationship("Fleet", back_populates="drivers")

    bookings = relationship("Booking", back_populates="driver")
    cars = relationship("Car", secondary="bookings", back_populates="drivers")


class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20), default="AVAILABLE")

    bookings = relationship("Booking", back_populates="car")
    drivers = relationship("Driver", secondary="bookings", back_populates="cars")


class Booking(Base):
    """
    BẢNG TRUNG GIAN (Bridge/Junction Table):
    Giải quyết mối quan hệ Nhiều - Nhiều (N-N) giữa Driver và Car.
    """
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    
    driver_id = Column(Integer, ForeignKey("drivers.id", ondelete="CASCADE"), nullable=False)
    car_id = Column(Integer, ForeignKey("cars.id", ondelete="CASCADE"), nullable=False)

    driver = relationship("Driver", back_populates="bookings")
    car = relationship("Car", back_populates="bookings")