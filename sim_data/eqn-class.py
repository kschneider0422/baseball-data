

class Equation:
    
    def __init__(self, text):
        
        self.vars = set()
        self.lhs = {}
        self.rhs = [0] * 2
        
        if 'at' in text:
            var, coords = text.split(' is at ')
            self.vars.add(var)
            self.lhs[var] = 1
            x, y = coords.split(',')
            self.rhs[0] += int(x)
            self.rhs[1] += int(y)
        elif 'from' in text:
            var1, rest = text.split(' is ')
            coords, var2 = rest.split(' from ')
            self.vars.add(var1)
            self.vars.add(var2)
            self.lhs[var1] = 1
            self.lhs[var2] = -1
            x, y = coords.split(',')
            self.rhs[0] += int(x)
            self.rhs[1] += int(y)
        else:
            var1, rest = text.split(' is between ')
            var2, var3 = text.split(' and ')
            self.vars.add(var1)
            self.vars.add(var2)
            self.vars.add(var3)
            self.lhs[var1] = 2
            self.lhs[var2] = -1
            self.lhs[var3] = -1
            self.rhs[0] = 0
            self.rhs[1] = 0
            
    def __str__(self):
        out = ''
        for var in sorted(self.vars):
            coef = self.lhs[var]
            if out == '':
                if coef < 0:
                    out += '-'
                    if coef != -1:
                        out += f'{abs(coef)} '
                else:
                    if coef != 1:
                        out += f'{abs(coef)} '
                out += var
            else:
                if coef < 0:
                    out += ' - '
                    if coef != -1:
                        out += f'{abs(coef)} '
                    else:
                        if coef != 1:
                            out += f'{abs(coef)} '
                out += var
                
        return out
                        
                    

            
            

        
        
