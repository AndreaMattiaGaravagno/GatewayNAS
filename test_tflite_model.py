from GatewayNAS import GatewayNAS
import os

input_shape = (32,32,3)

#Each dataset must comply with the following structure
#main_directory/
#...class_a/
#......a_image_1.jpg
#......a_image_2.jpg
#...class_b/
#......b_image_1.jpg
#......b_image_2.jpg
path_to_training_set = '../datasets/cifar10/train'
val_split = 0.1
path_to_test_set = '../datasets/cifar10/test'

#whether or not to cache datasets in memory
#if the dataset cannot fit in the main memory, the application will crash
cache = False

#target: STM32L010RBT6
#75 CoreMark, 20 kiB RAM, 128 kiB Flash
#ram_upper_bound = 20480
#flash_upper_bound = 131072
#MACC_upper_bound = 750000 #CoreMark * 1e4

#target: STM32L412KB
#274 CoreMark, 40 kiB RAM, 128 kiB Flash
ram_upper_bound = 40960
flash_upper_bound = 131072
MACC_upper_bound = 2740000 #CoreMark * 1e4

peak_power_consumption = 2 #W - Watt

search_space_len = 19
epochs = 1
time_per_epoch = 80

energy_budget = peak_power_consumption * search_space_len * epochs * time_per_epoch #Ws - Watt second
time_budget = 60 * 60 * 60 # s - seconds

gatewayNAS = GatewayNAS(ram_upper_bound, flash_upper_bound, MACC_upper_bound, peak_power_consumption, energy_budget, time_budget, path_to_images=path_to_training_set, val_split=val_split, cache=cache, input_shape=input_shape)

path_to_tflite_model = "cifar_k_13_c_4.tflite"

gatewayNAS.test_tflite_model(path_to_test_set, path_to_tflite_model=path_to_tflite_model)
    
