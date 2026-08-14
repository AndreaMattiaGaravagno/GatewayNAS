# GatewayNAS

An automatic method for the design of Neural Networks (NNs) at the edge, enabling Machine Learning (ML) access even in privacy-sensitive Internet of Things (IoT) applications.

# News

* **2025/11** GatewayNAS has been officially published in IEEE Internet of Things Journal under the title: ["Searching Neural Architectures for Sensor Nodes on IoT Gateways"](https://ieeexplore.ieee.org/document/11045101)
* **2025/06** GatewayNAS has been accepted for publication in IEEE Internet of Things Journal

# How to use on Raspberry Pi and Jetson Nano

* Enable multiarch support for amd64 (it's needed to run the STM32's script used to measure Flash and RAM occupancy of candidates)
  * see https://wiki.debian.org/Multiarch/HOWTO
* Install libstdc++6 for amd64
* I also recommend the usage of [zram](https://wiki.debian.org/ZRam)
* When the search procedure is running it is better to disable unattended-upgrades and other services that could waste precious resources (e.g., multipathd or ModemManager if not needed)

# Citation

If you find the project useful, please consider citing our work:

    @article{garavagno2025searching,
        title={Searching neural architectures for sensor nodes on iot gateways},
        author={Garavagno, Andrea Mattia and Ragusa, Edoardo and Frisoli, Antonio and Gastaldo, Paolo},
        journal={IEEE Internet of Things Journal},
        volume={12},
        number={21},
        pages={44492--44501},
        year={2025},
        publisher={IEEE}
    }
