README CECS 427 Section 2 Assignment 1 Graphs

Authors:
	Christopher Bermodes
	Patrick Clark

Purpose of python app:
A python application that can handle ER random Graph generation, that can also analyze visualize graphs in a .gml file

Important notes:
* Python application was coded in Visual Studios community 2022 as the IDE (Integrated Development Environment)
* Instructions will be done with the assumption that the user is:
	- Visual Studios community 2022 and using the Developer command prompt
	- has both networkx and matplotlib modules already installed in the environment

User Instructions:
1. Copy / download contents of the assignment folder
2. Open graph.py with Visual Studios community 2022
3. Open the Developer Command Prompt tab on the bottom right of the IDE
4. Within the Developer Command Prompt issue command:
	python ./graph.py --create_random_graph 200 1.5 --multi_BFS 0 5 20 --analyze --plot --output final_graph.gml

* This will create 200 node graph and save a final_graph.gml file in the same folder of graph.py
5. To make graph.py read from a pre-defined .gml file issue command:

	python ./graph.py --input data.gml --analyze --plot
