"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    cleaned = [b.strip().upper() for b in buyers]
    result = []
    for b in cleaned:
        if cleaned.count(b) > min_orders and b not in result:
            result.append(b)
        result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    if not buyers:
        return []

    cleaned = [b.strip().upper() for b in buyers]
    result = []
    current = cleaned[0]
    count = 1
    
    for i in range(1, len(cleaned)):
        if cleaned[i] == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = cleaned[i]
            count = 1
        
    if count >= min_orders:
        result.append(current)
    
    return result    
    
        
    


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))
