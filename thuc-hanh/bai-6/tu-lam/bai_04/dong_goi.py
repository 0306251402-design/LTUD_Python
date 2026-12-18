from math import ceil
SUC_CHUA_MAC_DINH = 6
def tinh_dong_goi(so_banh , suc_chua = SUC_CHUA_MAC_DINH):
    so_hop = ceil(so_banh / suc_chua)
    cho_trong = (suc_chua - so_banh % suc_chua) % suc_chua
    return SUC_CHUA_MAC_DINH ,so_hop , cho_trong