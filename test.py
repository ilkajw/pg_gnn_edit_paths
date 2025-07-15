from utils.GraphLoader.GraphLoader import GraphDataset
from utils.io import load_edit_paths_from_file


def main():
    # Load the dataset with the GNNDataset class
    graph_dataset = GraphDataset(
        root='data',
        name='MUTAG',
        from_existing_data='TUDataset',
        task='graph_classification'
    )
    graph_dataset.create_nx_graphs()
    nx_graphs = graph_dataset.nx_graphs
    # load the edit paths from the file
    edit_paths = load_edit_paths_from_file(db_name='MUTAG', file_path='data')
    path_graphs = edit_paths[(0, 1)][0].create_edit_path_graphs(nx_graphs[0], nx_graphs[1], plotting=False, seed=42)


if __name__ == "__main__":
    main()