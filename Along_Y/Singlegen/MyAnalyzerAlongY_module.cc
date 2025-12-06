////////////////////////////////////////////////////////////////////////
// Class:       MyAnalyzer
// Plugin Type: analyzer (art v3_05_01)
// File:        MyAnalyzer_module.cc
//
// Generated at Tue Jan 25 14:53:38 2022 by Radwan Parvez using cetskelgen
// from cetlib version v3_10_00.
////////////////////////////////////////////////////////////////////////

#include "art/Framework/Core/EDAnalyzer.h"
#include "art/Framework/Core/ModuleMacros.h"
#include "art/Framework/Principal/Event.h"
#include "art/Framework/Principal/Handle.h"
#include "art/Framework/Principal/Run.h"
#include "art/Framework/Principal/SubRun.h"
#include "canvas/Utilities/InputTag.h"
#include "fhiclcpp/ParameterSet.h"
#include "messagefacility/MessageLogger/MessageLogger.h"


#include "Simulation/Particle.h"
#include "art_root_io/TFileService.h"
#include "TTree.h"


#include <chrono>
using namespace std::chrono;


class MyAnalyzer;

class MyAnalyzer : public art::EDAnalyzer {
public:
  explicit MyAnalyzer(fhicl::ParameterSet const& p);
  // The compiler-generated destructor is fine for non-base
  // classes without bare pointers or other resource use.

  // Plugins should not be copied or assigned.
  MyAnalyzer(MyAnalyzer const&) = delete;
  MyAnalyzer(MyAnalyzer&&) = delete;
  MyAnalyzer& operator=(MyAnalyzer const&) = delete;
  MyAnalyzer& operator=(MyAnalyzer&&) = delete;

  // Required functions.
  void analyze(art::Event const& e) override;

  // Selected optional functions.
  void beginJob() override;

private:

  // Declare member data here.
	std::string Position_Label;

	//art::ServiceHandle<art::TFileService> tfs;
	TTree* tree = new TTree("new_tree", "New_Tree");

	// ep = entry point (500 cm), fp = final point
	double X_init, X_ep, X_fp;
	double Y_init, Y_ep, Y_fp;
	double Z_init, Z_ep, Z_fp;
	double T_init, T_ep, T_fp;

	double Px_init, Px_ep, Px_fp;
	double Py_init, Py_ep, Py_fp;
	double Pz_init, Pz_ep, Pz_fp;
	double E_init, E_ep, E_fp;

};


MyAnalyzer::MyAnalyzer(fhicl::ParameterSet const& p)
  : EDAnalyzer{p}  // ,
  // More initializers here.
{
  // Call appropriate consumes<>() for any products to be retrieved by this module.
  Position_Label = p.get<std::string>("geantgen", "geantgen");
}

// Beginning of MyAnalyzer::analyze()
void MyAnalyzer::analyze(art::Event const& e)
{
  // To measure the execution time, we take start and stop time.
  // And measure duration.
  // Starting time
  auto start = high_resolution_clock::now();

  // Implementation of required member function here.
  art::Handle<std::vector<sim::Particle> > particleHandle;
  e.getByLabel(Position_Label, particleHandle);
  std::vector< art::Ptr<sim::Particle> > particlePtrVector;
  art::fill_ptr_vector(particlePtrVector, particleHandle);

  // Looping over the particles in particlePtrVector
  // Beginning of 1st For Loop.
  for (art::Ptr<sim::Particle> prtcl : particlePtrVector){
    // Selecting only Muons and Anti Muons which has no Mother particle.
    // Beginning of 1st 'if'
    if(std::abs(prtcl -> PdgCode()) == 13 && prtcl -> Mother() == 0){
        std::cout << "Hello From MyAnalyzer::analyze.\n"
                  << "This Event has Event ID: \n"
                  << e.id()
                  << std::endl << std::endl;

        std::cout << "Particle PDG Code (For Muon, it should be 13):"
                  << prtcl -> PdgCode()
                  << std::endl << std::endl;

        std::cout << "Mother Particle:"
                  << prtcl -> Mother()
                  << std::endl << std::endl;

        // We want to collect those particles which propagates at least 500cm.
        // To do that, we collect the total number of trajectory points for a
        // particle's flight, and will implement an if-else statement to ask,
        // if the difference between the i-th and initial y position of the
        // particle is less than 500 AND (i+1)-th and initial y position of
        // particle is greater or equal to 500, than Proceed.

        unsigned int number_of_trajectory_points = prtcl -> NumberTrajectoryPoints();
        // Beginning of 2nd For Loop
        for (unsigned int i = 0; i < number_of_trajectory_points ; i++){

          // Storing the value of initial, i-th and (i+1)-th y position
          double initial_y_position = prtcl -> Position(0).Y();
          double i_th_y_position = prtcl -> Position(i).Y();
          double i_plus_one_th_y_position = prtcl -> Position(i+1).Y();

          // Storing the value of differece between i-th to initial
          // and (i+1)-th to initial
          double i_th_to_initial_y_position_diff = i_th_y_position - initial_y_position;
          double i_plus_one_th_to_initial_y_position_diff = i_plus_one_th_y_position - initial_y_position;

          // Beginning of 2nd 'if'
          if(i_th_to_initial_y_position_diff < 500 && i_plus_one_th_to_initial_y_position_diff >= 500){
            std::cout << "FOUND! Particle is exceeding the barrier..." << std::endl;

            // Now, we want to select either i-th or (i+1)-th position where
            // i-th and (i+1)-th y position is in the opposite sides of the
            // 500cm distance barrier. We need to select that position which
            // is nearer to the 500cm distance barrier.

            // barrier = 500cm
            double i_th_to_barrier_y_position_diff = std::abs(500 - i_th_to_initial_y_position_diff);
            double i_plus_one_th_to_barrier_y_position_diff = std::abs(500 - i_plus_one_th_to_initial_y_position_diff);

            // Beginning of 3rd 'if'
            if(i_th_to_barrier_y_position_diff < i_plus_one_th_to_barrier_y_position_diff){

              X_ep = prtcl -> Position(i).X();
              Y_ep = prtcl -> Position(i).Y();
              Z_ep = prtcl -> Position(i).Z();
              T_ep = prtcl -> Position(i).T();

              Px_ep = prtcl -> Momentum(i).Px();
              Py_ep = prtcl -> Momentum(i).Py();
              Pz_ep = prtcl -> Momentum(i).Pz();
              E_ep = prtcl -> Momentum(i).E();
             }
             // Closing of 3rd 'if'
             // Beginning of 3rd 'else'
             else{
               X_ep = prtcl -> Position(i+1).X();
               Y_ep = prtcl -> Position(i+1).Y();
               Z_ep = prtcl -> Position(i+1).Z();
               T_ep = prtcl -> Position(i+1).T();

               Px_ep = prtcl -> Momentum(i+1).Px();
               Py_ep = prtcl -> Momentum(i+1).Py();
               Pz_ep = prtcl -> Momentum(i+1).Pz();
               E_ep = prtcl -> Momentum(i+1).E();
             }
             // Closing of 3rd 'else'
          }
          // Closing of 2nd 'if'

          // Beginning of 2nd 'else'
          else{continue;}
          // Closing of 2nd 'else'

        }
        // Closing of 2nd For Loop

        // Collect the initial and final state parameters of the particles.
        X_init = prtcl -> Vx();   X_fp = prtcl -> EndX();
        Y_init = prtcl -> Vy();   Y_fp = prtcl -> EndY();
        Z_init = prtcl -> Vz();   Z_fp = prtcl -> EndZ();
        T_init = prtcl -> T();    T_fp = prtcl -> EndT();

        Px_init = prtcl -> Px();    Px_fp = prtcl -> EndPx();
        Py_init = prtcl -> Py();    Py_fp = prtcl -> EndPy();
        Pz_init = prtcl -> Pz();    Pz_fp = prtcl -> EndPz();
        E_init = prtcl -> E();    E_fp = prtcl -> EndE();

        // Fill the Tree
        tree -> Fill();
    }
    // Closing of 1st 'if'

    // Beginning of 1st 'else'
    else{continue;}
    // Closing of 1st 'else'

  }
  // Closing of 1st For Loop

  // Stoping time
  auto stop = high_resolution_clock::now();

  // Duration
  auto duration = duration_cast<microseconds>(stop - start);

  // Print the Duration
  std::cout << "Time taken by MyAnalyzer::analyze() is "
            << duration.count() << " microseconds" << std::endl;
}
// Closing of MyAnalyzer::analyze()


void MyAnalyzer::beginJob()
{
  // Implementation of optional member function here.
  //art::ServiceHandle<art::TFileService> tfs;
  //tree = tfs->make<TTree>("my_ana_tree", "My_Analyzer_Tree");

  tree -> Branch("X_init", &X_init, "X_init/D");
  tree -> Branch("X_ep", &X_ep, "X_ep/D");
  tree -> Branch("X_fp", &X_fp, "X_fp/D");
  tree -> Branch("Y_init", &Y_init, "Y_init/D");
  tree -> Branch("Y_ep", &Y_ep, "Y_ep/D");
  tree -> Branch("Y_fp", &Y_fp, "Y_fp/D");
  tree -> Branch("Z_init", &Z_init, "Z_init/D");
  tree -> Branch("Z_ep", &Z_ep, "Z_ep/D");
  tree -> Branch("Z_fp", &Z_fp, "Z_fp/D");
  tree -> Branch("T_init", &T_init, "T_init/D");
  tree -> Branch("T_ep", &T_ep, "T_ep/D");
  tree -> Branch("T_fp", &T_fp, "T_fp/D");

  tree -> Branch("Px_init", &Px_init, "Px_init/D");
  tree -> Branch("Px_ep", &Px_ep, "Px_ep/D");
  tree -> Branch("Px_fp", &Px_fp, "Px_fp/D");
  tree -> Branch("Py_init", &Py_init, "Py_init/D");
  tree -> Branch("Py_ep", &Py_ep, "Py_ep/D");
  tree -> Branch("Py_fp", &Py_fp, "Py_fp/D");
  tree -> Branch("Pz_init", &Pz_init, "Pz_init/D");
  tree -> Branch("Pz_ep", &Pz_ep, "Pz_ep/D");
  tree -> Branch("Pz_fp", &Pz_fp, "Pz_fp/D");
  tree -> Branch("E_init", &E_init, "E_init/D");
  tree -> Branch("E_ep", &E_ep, "E_ep/D");
  tree -> Branch("E_fp", &E_fp, "E_fp/D");


}

DEFINE_ART_MODULE(MyAnalyzer)
