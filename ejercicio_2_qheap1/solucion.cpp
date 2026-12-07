#include <iostream>
#include <vector>
#include <unordered_map>
#include <algorithm>

using namespace std;

class MinHeap {
private:
    vector<int> heap;
    unordered_map<int, int> posiciones;
    
    void intercambiar (int i, int j){
        swap (heap[i], heap[j]);
        
        posiciones[heap[i]] = i;
        posiciones[heap[j]] = j;
    }
    
    void subir (int i) {
        while (i>0){
            int padre = (i -1)/2;
            if (heap[i] >= heap[padre])
            break;
        intercambiar(i,padre);
        i = padre;
        }
    }
    
    void bajar(int i) {
        int n = heap.size();
        
        while (true) {
            int izq = 2*i+1;
            int der = 2*i+2;
            int menor= i;
            
            if(izq < n && heap[izq] < heap[menor])
                menor = izq;
            
            if(der < n && heap[der] < heap[menor])
                menor = der;
            
            if (menor == i)
                break;
            
            intercambiar(i, menor);
            i = menor;
        }
    }
    
public:
void insertar(int valor){
        heap.push_back(valor);
        
        int i = heap.size() - 1;
        posiciones[valor] = i;
        
        subir(i);
    }
    
    void eliminar(int valor){
        int i = posiciones.at(valor);
        int ultimo = heap.size() - 1;
        
        intercambiar(i, ultimo);
        
        heap.pop_back();
        posiciones.erase(valor);
        
        if (i < static_cast<int>(heap.size())) {
            if (i>0 && heap[i]<heap[(i-1)/2])
                subir(i);
            else
                bajar(i);
        }
        
    }
    
    int obtenerMin() {
        return heap[0];
    }
};

int main() {
    MinHeap monticulo;
    
    int q;
    cin >> q;
    
    while (q--){
        int tipo,valor;
        cin>>tipo;
        
        if (tipo ==1){
            cin >> valor;
            monticulo.insertar(valor);
        }
        else if (tipo == 2){
            cin >> valor;
            monticulo.eliminar(valor);
        }
        else if (tipo == 3){
            cout << monticulo.obtenerMin() << '\n';
        }
    }
    
    return 0;
}