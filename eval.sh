baseline_data_path="datasets/SpamAssasin.csv"
header="training_set,split_acc"
for dataset_path in datasets/*
do
	name=$(basename $dataset_path | sed 's/.csv//')
	header="$header,$name"
done
echo $header

for model_path in models/*
do
	name=$(basename $model_path)
	split_acc=$(./spam.py -s -m $model_path)
	line="$name,$split_acc"
	for dataset_path in datasets/*
	do
		line="$line,$(./spam.py -m $model_path -e $dataset_path)"
	done
	echo $line
done
