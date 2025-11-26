import scapy.all as scapy
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTableWidget, QTableWidgetItem 

cans, unans = scapy.srp(scapy.Ether(dst="ff:ff:ff:ff:ff:ff")/scapy.ARP(pdst="192.168.1.0/24"), timeout=2)
adrrs = []
for s, r in cans:
    adrrs.append([r[scapy.Ether].src, r[scapy.ARP].psrc])

print(adrrs)

if __name__ == '__main__':

    app = QApplication(sys.argv)

    w = QWidget()
    w.setGeometry(100, 100, 600, 400)

    table = QTableWidget(w)
    table.setColumnCount(2)
    table.setHorizontalHeaderLabels(['MAC', 'IP'])
    table.setRowCount(len(adrrs))
    for i in range(len(adrrs)):
        for j in range(len(adrrs[0])):
            table.setItem(i, j, QTableWidgetItem(adrrs[i][j]))
    w.show()
    sys.exit(app.exec_())



