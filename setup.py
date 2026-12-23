'''
The setup.py file is an essential part of packaging and distributing Python
Projects.
'''



from setuptools import find_packages,setup
from typing import List

def get_requirements()->List[str]:
    """_summary_
    This function will return list of rquirements

    Returns:
        List[str]: _description_
    """
    requirement_list:List[str]=[]
    try:
        with open('requirements.txt','r') as file:
            #Read lines from the files
            lines=file.readlines()
            #Process each line
            for line in lines:
                requirement=line.strip()
                ##ignore empty lines and -e .
                if requirement and requirement!= '-e .':
                    requirement_list.append(requirement)
    except FileNotFoundError:
        print("requiremnents.txt file not found")
        
    return requirement_list

setup(
    name="NetworkSecurity",
    version="0.0.1",
    author="Soumava Ghoshal",
    author_email="soumavaghoshal2005@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)             