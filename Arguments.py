import os
shutdown = input( "Do you wish to shutdown your computer ? (yes / no): ").lower()

if shutdown == 'no':
    exit()
else:
    os.system("shutdown /s /t l")