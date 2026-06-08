from setuptools import find_packages, setup

package_name = 'my_first_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='sccoutmini',
    maintainer_email='shanjiangca@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
	"hello_node = my_first_package.hello_node:main",
	"hello_subscriber = my_first_package.hello_subscriber:main",
    "draw_circle = my_first_package.draw_circle:main",
    "pose_subscriber = my_first_package.pose_subscriber:main",
        ],
    },
)
