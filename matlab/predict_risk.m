function [prediction, score] = predict_risk(temp, platelets, wbc, ast, creatinine)
    % Load the trained model
    persistent mdl;
    if isempty(mdl)
        load('ebola_model.mat', 'mdl');
    end

    % Create input table
    inputData = table(temp, platelets, wbc, ast, creatinine, ...
        'VariableNames', {'Temperature', 'Platelets', 'WBC', 'AST', 'Creatinine'});
    
    % Predict
    [pred_label, scores] = predict(mdl, inputData);
    
    % Extract outputs
    prediction = double(string(pred_label(1))); % Convert categorical to double
    score = scores(1, 2); % Probability of class '1' (Has_Ebola)
end
