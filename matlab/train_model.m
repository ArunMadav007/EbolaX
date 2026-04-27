% EbolaX: Train Machine Learning Model
% This script loads the combined clinical dataset, trains a classification model,
% and saves it for use by the Flask API.

disp('Starting MATLAB ML Training...');

% 1. Load the dataset (Combined from user uploads & synthetic)
opts = detectImportOptions('..\data\combined_dataset.csv');
data = readtable('..\data\combined_dataset.csv', opts);

fprintf('Loaded %d clinical records.\n', size(data, 1));

% Convert 'Has_Ebola' to categorical for classification
data.Has_Ebola = categorical(data.Has_Ebola);

% 2. Split data into training (80%) and testing (20%)
cv = cvpartition(size(data,1),'HoldOut',0.2);
idx = cv.test;
dataTrain = data(~idx,:);
dataTest  = data(idx,:);

% 3. Train a Classification Tree Model
% Features: Temperature, Platelets, WBC, AST, Creatinine
% Predictor: Has_Ebola
disp('Training the AI Decision Tree model...');
mdl = fitctree(dataTrain, 'Has_Ebola', ...
    'PredictorNames', {'Temperature', 'Platelets', 'WBC', 'AST', 'Creatinine'});

% 4. Evaluate the Model
predictions = predict(mdl, dataTest);
accuracy = sum(predictions == dataTest.Has_Ebola) / numel(dataTest.Has_Ebola);
fprintf('Model Training Complete.\nAccuracy on Test Set: %.2f%%\n', accuracy * 100);

% 5. Save the trained model to disk
save('ebola_model.mat', 'mdl');
disp('Model saved successfully as ebola_model.mat. The server is ready.');

% (Optional for Viva) View the Decision Tree
% view(mdl, 'Mode', 'graph');
