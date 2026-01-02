#include <iostream>
#include <string>

int main(int argc, char* argv[]) {
    // Print what we received
    std::cout << "C++ received " << argc << " arguments:" << std::endl;
    
    for (int i = 0; i < argc; i++) {
        std::cout << "  argv[" << i << "] = " << argv[i] << std::endl;
    }
    
    // Return JSON response
    std::cout << "{"
              << "\"status\": \"success\", "
              << "\"message\": \"Hello from C++!\", "
              << "\"received_args\": " << (argc - 1)
              << "}" << std::endl;
    
    return 0;
}

