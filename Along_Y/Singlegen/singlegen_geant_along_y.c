void singlegen_geant_along_y(){
  //// Getting the File
  TFile* input = new TFile("my_analyzer_output.hist.root", "read");
  input -> pwd();
  input -> ls();

  //// Getting the Tree
  TTree* tree = (TTree*)input -> Get("new_tree");

  //// Declaring Variables
  // Position Vector Component variables
  double X_init, X_ep, X_ep_NS, X_fp, X_fp_NS; // NS = Not Scattered
  double Y_init, Y_ep, Y_ep_NS, Y_fp, Y_fp_NS;
  double Z_init, Z_ep, Z_ep_NS, Z_fp, Z_fp_NS;
  double T_init, T_ep, T_ep_NS, T_fp, T_fp_NS; // T_ep_NS and T_fp_NS are not needed. But I still taking them to make the code symmetric.

  // Position Vector Difference variables
  double X_ep_diff, X_ep_NS_diff, X_fp_diff, X_fp_NS_diff;
  double Y_ep_diff, Y_ep_NS_diff, Y_fp_diff, Y_fp_NS_diff;
  double Z_ep_diff, Z_ep_NS_diff, Z_fp_diff, Z_fp_NS_diff;
  double T_ep_diff, T_ep_NS_diff, T_fp_diff, T_fp_NS_diff;

  // Position Vector Difference Squared variables
  double X_ep_diffsq, X_ep_NS_diffsq, X_fp_diffsq, X_fp_NS_diffsq;
  double Y_ep_diffsq, Y_ep_NS_diffsq, Y_fp_diffsq, Y_fp_NS_diffsq;
  double Z_ep_diffsq, Z_ep_NS_diffsq, Z_fp_diffsq, Z_fp_NS_diffsq;
  double T_ep_diffsq, T_ep_NS_diffsq, T_fp_diffsq, T_fp_NS_diffsq;

  // Momentum Vector Component variables
  double Px_init, Px_ep, Px_ep_NS, Px_fp, Px_fp_NS; // NS = Not Scattered
  double Py_init, Py_ep, Py_ep_NS, Py_fp, Py_fp_NS;
  double Pz_init, Pz_ep, Pz_ep_NS, Pz_fp, Pz_fp_NS;
  double E_init, E_ep, E_ep_NS, E_fp, E_fp_NS; // E_ep_NS and E_fp_NS are not needed. But I'm still taking them to make the code symmetric.

  // Momentum Vector Difference variables
  double Px_ep_diff, Px_ep_NS_diff, Px_fp_diff, Px_fp_NS_diff;
  double Py_ep_diff, Py_ep_NS_diff, Py_fp_diff, Py_fp_NS_diff;
  double Pz_ep_diff, Pz_ep_NS_diff, Pz_fp_diff, Pz_fp_NS_diff;
  double E_ep_diff, E_ep_NS_diff, E_fp_diff, E_fp_NS_diff;

  // Momentum Vector Difference Squared variables
  double Px_ep_diffsq, Px_ep_NS_diffsq, Px_fp_diffsq, Px_fp_NS_diffsq;
  double Py_ep_diffsq, Py_ep_NS_diffsq, Py_fp_diffsq, Py_fp_NS_diffsq;
  double Pz_ep_diffsq, Pz_ep_NS_diffsq, Pz_fp_diffsq, Pz_fp_NS_diffsq;
  double E_ep_diffsq, E_ep_NS_diffsq, E_fp_diffsq, E_fp_NS_diffsq;

  // Measuring variables
  double geant_entry_point_prop_dist, geant_entry_point_prop_dist_NS;
  double geant_entry_point_momentum, geant_entry_point_momentum_NS;
  double geant_entry_point_energy_diff;
  double geant_entry_point_time_elapsed;
  double geant_final_point_prop_dist, geant_final_point_prop_dist_NS;
  double geant_final_point_momentum, geant_final_point_momentum_NS;
  double geant_final_point_energy_diff;
  double geant_final_point_time_elapsed;

  // Angle variables
  double rad_to_deg = 180/3.1416;
  double geant_entry_point_position_angle;
  double geant_entry_point_momentum_angle;
  double geant_final_point_position_angle;
  double geant_final_point_momentum_angle;


  //// Taking position vector values from tree
  tree -> SetBranchAddress("X_init", &X_init);
  tree -> SetBranchAddress("X_ep", &X_ep);
  tree -> SetBranchAddress("X_fp", &X_fp);
  tree -> SetBranchAddress("Y_init", &Y_init);
  tree -> SetBranchAddress("Y_ep", &Y_ep);
  tree -> SetBranchAddress("Y_fp", &Y_fp);
  tree -> SetBranchAddress("Z_init", &Z_init);
  tree -> SetBranchAddress("Z_ep", &Z_ep);
  tree -> SetBranchAddress("Z_fp", &Z_fp);
  tree -> SetBranchAddress("T_init", &T_init);
  tree -> SetBranchAddress("T_ep", &T_ep);
  tree -> SetBranchAddress("T_fp", &T_fp);

  // Taking momentum vector values from tree
  tree -> SetBranchAddress("Px_init", &Px_init);
  tree -> SetBranchAddress("Px_ep", &Px_ep);
  tree -> SetBranchAddress("Px_fp", &Px_fp);
  tree -> SetBranchAddress("Py_init", &Py_init);
  tree -> SetBranchAddress("Py_ep", &Py_ep);
  tree -> SetBranchAddress("Py_fp", &Py_fp);
  tree -> SetBranchAddress("Pz_init", &Pz_init);
  tree -> SetBranchAddress("Pz_ep", &Pz_ep);
  tree -> SetBranchAddress("Pz_fp", &Pz_fp);
  tree -> SetBranchAddress("E_init", &E_init);
  tree -> SetBranchAddress("E_ep", &E_ep);
  tree -> SetBranchAddress("E_fp", &E_fp);


  // Create a text file to store the values
  fstream file;
  file.open("singlegen_geant_along_y_data.txt", ios::out);

  // Cout number of entries in the tree
  int entries = tree -> GetEntries();
  cout << "Number of Entries: " << entries << endl;

  // Store the variables, cout and fill the histograms
  for(int i=0; i<entries; i++){
	tree -> GetEntry(i);

  //// Assigning Non Scattered Vector's Components
  // Non Scattered position vector
  X_ep_NS = X_init; X_fp_NS = X_init;
  Y_ep_NS = Y_ep; Y_fp_NS = Y_fp;
  Z_ep_NS = Z_init; Z_fp_NS = Z_init;
  T_ep_NS = T_ep; T_fp_NS = T_fp;

  // Non Scattered momentum vector
  Px_ep_NS = Px_init; Px_fp_NS = Px_init;
  Py_ep_NS = Py_ep; Py_fp_NS = Py_fp;
  Pz_ep_NS = Pz_init; Pz_fp_NS = Pz_init;
  E_ep_NS = E_ep; E_fp_NS = E_fp;



  //// Calculating difference squares
  // X diffs at Entry Point
  X_ep_diff = X_ep - X_init;
	X_ep_diffsq = TMath::Power(X_ep_diff, 2);
  X_ep_NS_diff = X_ep_NS - X_init;
	X_ep_NS_diffsq = TMath::Power(X_ep_NS_diff, 2);

  // Y diffs at Entry Point
  Y_ep_diff = Y_ep - Y_init;
	Y_ep_diffsq = TMath::Power(Y_ep_diff, 2);
  Y_ep_NS_diff = Y_ep_NS - Y_init;
	Y_ep_NS_diffsq = TMath::Power(Y_ep_NS_diff, 2);

  // Z diffs at Entry Point
  Z_ep_diff = Z_ep - Z_init;
	Z_ep_diffsq = TMath::Power(Z_ep_diff, 2);
  Z_ep_NS_diff = Z_ep_NS - Z_init;
	Z_ep_NS_diffsq = TMath::Power(Z_ep_NS_diff, 2);

  // T diffs at Entry Point
  T_ep_diff = T_ep - T_init;
	T_ep_diffsq = TMath::Power(T_ep_diff, 2);
  T_ep_NS_diff = T_ep_NS - T_init;
	T_ep_NS_diffsq = TMath::Power(T_ep_NS_diff, 2);


  // X diffs at Final Point
  X_fp_diff = X_fp - X_init;
	X_fp_diffsq = TMath::Power(X_fp_diff, 2);
  X_fp_NS_diff = X_fp_NS - X_init;
	X_fp_NS_diffsq = TMath::Power(X_fp_NS_diff, 2);

  // Y diffs at Final Point
  Y_fp_diff = Y_fp - Y_init;
	Y_fp_diffsq = TMath::Power(Y_fp_diff, 2);
  Y_fp_NS_diff = Y_fp_NS - Y_init;
	Y_fp_NS_diffsq = TMath::Power(Y_fp_NS_diff, 2);

  // Z diffs at Final Point
  Z_fp_diff = Z_fp - Z_init;
	Z_fp_diffsq = TMath::Power(Z_fp_diff, 2);
  Z_fp_NS_diff = Z_fp_NS - Z_init;
	Z_fp_NS_diffsq = TMath::Power(Z_fp_NS_diff, 2);

  // T diffs at Final Point
  T_fp_diff = T_fp - T_init;
	T_fp_diffsq = TMath::Power(T_fp_diff, 2);
  T_fp_NS_diff = T_fp_NS - T_init;
	T_fp_NS_diffsq = TMath::Power(T_fp_NS_diff, 2);




  // Px diffs at Entry Point
  Px_ep_diff = Px_ep - Px_init;
	Px_ep_diffsq = TMath::Power(Px_ep_diff, 2);
  Px_ep_NS_diff = Px_ep_NS - Px_init;
	Px_ep_NS_diffsq = TMath::Power(Px_ep_NS_diff, 2);

  // Py diffs at Entry Point
  Py_ep_diff = Py_ep - Py_init;
	Py_ep_diffsq = TMath::Power(Py_ep_diff, 2);
  Py_ep_NS_diff = Py_ep_NS - Py_init;
	Py_ep_NS_diffsq = TMath::Power(Py_ep_NS_diff, 2);

  // Pz diffs at Entry Point
  Pz_ep_diff = Pz_ep - Pz_init;
	Py_ep_diffsq = TMath::Power(Pz_ep_diff, 2);
  Pz_ep_NS_diff = Pz_ep_NS - Pz_init;
	Pz_ep_NS_diffsq = TMath::Power(Pz_ep_NS_diff, 2);

  // E diffs at Entry Point
  E_ep_diff = E_ep - E_init;
	E_ep_diffsq = TMath::Power(E_ep_diff, 2);
  E_ep_NS_diff = E_ep_NS - E_init;
	E_ep_NS_diffsq = TMath::Power(E_ep_NS_diff, 2);


  // Px diffs at Final Point
  Px_fp_diff = Px_fp - Px_init;
	Px_fp_diffsq = TMath::Power(Px_fp_diff, 2);
  Px_fp_NS_diff = Px_fp_NS - Px_init;
	Px_fp_NS_diffsq = TMath::Power(Px_fp_NS_diff, 2);

  // Py diffs at Final Point
  Py_fp_diff = Py_fp - Py_init;
	Py_fp_diffsq = TMath::Power(Py_fp_diff, 2);
  Py_fp_NS_diff = Py_fp_NS - Py_init;
	Py_fp_NS_diffsq = TMath::Power(Py_fp_NS_diff, 2);

  // Pz diffs at Final Point
  Pz_fp_diff = Pz_fp - Pz_init;
	Pz_fp_diffsq = TMath::Power(Pz_fp_diff, 2);
  Pz_fp_NS_diff = Pz_fp_NS - Pz_init;
	Pz_fp_NS_diffsq = TMath::Power(Pz_fp_NS_diff, 2);

  // E diffs at Final Point
  E_fp_diff = E_fp - E_init;
	E_fp_diffsq = TMath::Power(E_fp_diff, 2);
  E_fp_NS_diff = E_fp_NS - E_init;
	E_fp_NS_diffsq = TMath::Power(E_fp_NS_diff, 2);




  //// Entry Point Propagation Distances
  geant_entry_point_prop_dist = TMath::Sqrt(X_ep_diffsq + Y_ep_diffsq + Z_ep_diffsq);
  geant_entry_point_prop_dist_NS = TMath::Sqrt(X_ep_NS_diffsq + Y_ep_NS_diffsq + Z_ep_NS_diffsq);

  //// Entry Point Momentum
  geant_entry_point_momentum = TMath::Sqrt(Px_ep_diffsq + Py_ep_diffsq + Pz_ep_diffsq);
  geant_entry_point_momentum_NS = TMath::Sqrt(Px_ep_NS_diffsq + Py_ep_NS_diffsq + Pz_ep_NS_diffsq);

  //// Entry Point Energy Difference
  geant_entry_point_energy_diff = TMath::Abs(E_ep_diff);

  //// Entry Point Position Space Angle
  geant_entry_point_position_angle = TMath::ACos(geant_entry_point_prop_dist_NS / geant_entry_point_prop_dist) * rad_to_deg;

  //// Entry Point Momentum Space Angle
  geant_entry_point_momentum_angle = TMath::ACos(geant_entry_point_momentum_NS / geant_entry_point_momentum) * rad_to_deg;

  //// Entry Point Time Elapsed
  geant_entry_point_time_elapsed = TMath::Abs(T_ep_diff);


  //// Final Point Propagation Distances
  geant_final_point_prop_dist = TMath::Sqrt(X_fp_diffsq + Y_fp_diffsq + Z_fp_diffsq);
  geant_final_point_prop_dist_NS = TMath::Sqrt(X_fp_NS_diffsq + Y_fp_NS_diffsq + Z_fp_NS_diffsq);

  //// Final Point Momentum
  geant_final_point_momentum = TMath::Sqrt(Px_fp_diffsq + Py_fp_diffsq + Pz_fp_diffsq);
  geant_final_point_momentum_NS = TMath::Sqrt(Px_fp_NS_diffsq + Py_fp_NS_diffsq + Pz_fp_NS_diffsq);

  //// Final Point Energy Difference
  geant_final_point_energy_diff = TMath::Abs(E_fp_diff);

  //// Final Point Position Space Angle
  geant_final_point_position_angle = TMath::ACos(geant_final_point_prop_dist_NS / geant_final_point_prop_dist) * rad_to_deg;

  //// Final Point Momentum Space Angle
  geant_final_point_momentum_angle = TMath::ACos(geant_final_point_momentum_NS / geant_final_point_momentum) * rad_to_deg;

  //// Final Point Time Elapsed
  geant_final_point_time_elapsed = TMath::Abs(T_fp_diff);


  std::cout << "final point prop dist: " << geant_final_point_prop_dist << std::endl;


  //// Store The Values In The File
  file << geant_entry_point_prop_dist <<" "<< geant_entry_point_energy_diff <<" "<< geant_entry_point_position_angle <<" "<< geant_entry_point_momentum_angle <<" "<< geant_entry_point_time_elapsed <<" "<< geant_final_point_prop_dist <<" "<< geant_final_point_energy_diff <<" "<< geant_final_point_position_angle <<" "<< geant_final_point_momentum_angle <<" "<< geant_final_point_time_elapsed << endl;

  }

  file.close();

}
